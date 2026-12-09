
from datetime import datetime
from dependencies.database import get_db_connection


def make_deposit(account_id: int, amount: float, user_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # Vérifier que le compte appartient à l'utilisateur
        cursor.execute(
            """
            SELECT balance FROM accounts
            WHERE account_id = ? AND user_id = ?
            """,
            (account_id, user_id)
        )
        account = cursor.fetchone()

        if account is None:
            raise ValueError("Compte introuvable ou accès non autorisé.")

        # Mettre à jour le solde
        new_balance = account["balance"] + amount

        cursor.execute(
            """
            UPDATE accounts
            SET balance = ?, updated_at = ?
            WHERE account_id = ? AND user_id = ?
            """,
            (new_balance, datetime.now().isoformat(), account_id, user_id)
        )

        # Enregistrer la transaction
        cursor.execute(
            """
            INSERT INTO transactions (
                account_id, amount, transaction_type, created_at
            )
            VALUES (?, ?, 'credit', ?)
            """,
            (account_id, amount, datetime.now().isoformat())
        )

        conn.commit()
        return {"account_id": account_id, "new_balance": new_balance}

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
        
        
#Fonction de retrait  

def make_withdrawal(account_id: int, amount: float, user_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            SELECT balance FROM accounts
            WHERE account_id = ? AND user_id = ?
            """,
            (account_id, user_id)
        )
        account = cursor.fetchone()

        if account is None:
            raise ValueError("Compte introuvable ou accès non autorisé.")

        if account["balance"] < amount:
            raise ValueError("Solde insuffisant.")

        new_balance = account["balance"] - amount

        cursor.execute(
            """
            UPDATE accounts
            SET balance = ?, updated_at = ?
            WHERE account_id = ? AND user_id = ?
            """,
            (new_balance, datetime.now().isoformat(), account_id, user_id)
        )

        cursor.execute(
            """
            INSERT INTO transactions (
                account_id, amount, transaction_type, created_at
            )
            VALUES (?, ?, 'debit', ?)
            """,
            (account_id, amount, datetime.now().isoformat())
        )

        conn.commit()
        return {"account_id": account_id, "new_balance": new_balance}

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()





def get_my_transactions(
    user_id: int,
    date_debut: str = None,
    date_fin: str = None
):
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        query = """
            SELECT
                transactions.transaction_id,
                transactions.account_id,
                transactions.amount,
                transactions.transaction_type,
                transactions.created_at
            FROM transactions
            INNER JOIN accounts
                ON transactions.account_id = accounts.account_id
            WHERE accounts.user_id = ?
        """

        params = [user_id]

        # Filtrer à partir de la date de début
        if date_debut:
            query += " AND date(transactions.created_at) >= date(?)"
            params.append(date_debut)

        # Filtrer jusqu'à la date de fin
        if date_fin:
            query += " AND date(transactions.created_at) <= date(?)"
            params.append(date_fin)

        query += " ORDER BY transactions.created_at DESC"

        cursor.execute(query, params)

        return cursor.fetchall()

    finally:
        conn.close()

