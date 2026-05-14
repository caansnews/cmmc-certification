from sqlalchemy import text

def safe_count(db, table, where=None):
    try:
        # Check if table exists
        exists = db.execute(
            text(f"SELECT name FROM sqlite_master WHERE type='table' AND name='{table}'")
        ).scalar()

        if not exists:
            return 0

        # Build query
        if where:
            query = f"SELECT COUNT(*) FROM {table} WHERE {where}"
        else:
            query = f"SELECT COUNT(*) FROM {table}"

        return db.execute(text(query)).scalar() or 0

    except Exception:
        return 0