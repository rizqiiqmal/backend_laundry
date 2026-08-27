import os

from sqlalchemy import MetaData, create_engine, select, text


source_url = os.environ.get("MYSQL_DATABASE_URL")
target_url = os.environ.get("DATABASE_URL")
if not source_url or not target_url:
    raise SystemExit("MYSQL_DATABASE_URL dan DATABASE_URL wajib diisi")

source_engine = create_engine(source_url)
target_engine = create_engine(target_url)
source_metadata = MetaData()
target_metadata = MetaData()
source_metadata.reflect(bind=source_engine)
target_metadata.reflect(bind=target_engine)

table_names = ["layanan", "pelanggan", "users", "transaksi", "notifikasi"]

with source_engine.connect() as source_connection, target_engine.begin() as target_connection:
    for table_name in table_names:
        source_table = source_metadata.tables[table_name]
        target_table = target_metadata.tables[table_name]
        rows = [dict(row._mapping) for row in source_connection.execute(select(source_table))]
        if rows:
            target_connection.execute(target_table.insert(), rows)
        print(f"{table_name}: {len(rows)} baris")

    for table_name in table_names:
        target_connection.execute(
            text(
                "SELECT setval(pg_get_serial_sequence(:table_name, 'id'), "
                "COALESCE((SELECT MAX(id) FROM \"" + table_name + "\"), 1), "
                "(SELECT COUNT(*) > 0 FROM \"" + table_name + "\"))"
            ),
            {"table_name": table_name},
        )

print("DATA_MIGRATION_OK")