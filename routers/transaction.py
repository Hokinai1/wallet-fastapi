
from fastapi import APIRouter, Depends, HTTPException
from models.transaction import TransactionCreate
from models.custom import CustomUser
from auth.user import get_current_user
from repositories.transaction import make_deposit, make_withdrawal
from repositories.transaction import (
    make_deposit,
    make_withdrawal,
    get_my_transactions
)

import csv
import io
from fastapi.responses import StreamingResponse
from datetime import datetime

router = APIRouter(
    prefix="/transactions",
    tags=["Transaction Management"]
)


@router.post("/deposit")
def deposit(
    transaction: TransactionCreate,
    current_user: CustomUser = Depends(get_current_user)
):
    try:
        result = make_deposit(
            transaction.account_id,
            transaction.amount,
            current_user.user_id
        )
        return {
            "message": "Dépôt effectué avec succès.",
            "data": result
        }
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@router.post("/withdraw")
def withdraw(
    transaction: TransactionCreate,
    current_user: CustomUser = Depends(get_current_user)
):
    try:
        result = make_withdrawal(
            transaction.account_id,
            transaction.amount,
            current_user.user_id
        )
        return {
            "message": "Retrait effectué avec succès.",
            "data": result
        }
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))




@router.get("/history")
def get_transaction_history(
    date_debut: str = None,
    date_fin: str = None,
    current_user: CustomUser = Depends(get_current_user)
):
    # Vérifier le format des dates
    try:
        if date_debut:
            datetime.strptime(date_debut, "%Y-%m-%d")

        if date_fin:
            datetime.strptime(date_fin, "%Y-%m-%d")

        if date_debut and date_fin and date_debut > date_fin:
            raise ValueError("La date de début doit précéder la date de fin.")

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Dates invalides. Utilisez le format AAAA-MM-JJ et vérifiez la période."
        )

    return get_my_transactions(
        current_user.user_id,
        date_debut,
        date_fin
    )



@router.get("/export")
def export_transactions(
    current_user: CustomUser = Depends(get_current_user)
):
    transactions = get_my_transactions(current_user.user_id)

    output = io.StringIO()
    writer = csv.writer(output, delimiter=";")

    # En-têtes du fichier CSV
    writer.writerow([
        "Numéro de transaction",
        "Numéro de compte",
        "Type de transaction",
        "Montant",
        "Date"
    ])

    # Données des transactions
    for transaction in transactions:
        writer.writerow([
            transaction["transaction_id"],
            transaction["account_id"],
            transaction["transaction_type"],
            transaction["amount"],
            transaction["created_at"]
        ])

    # Préparer le fichier à télécharger
    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv; charset=utf-8",
        headers={
            "Content-Disposition":
                "attachment; filename=historique_transactions.csv"
        }
    )
