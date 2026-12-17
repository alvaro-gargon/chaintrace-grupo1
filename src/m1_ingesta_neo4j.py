from src.config import NEO4J_PASSWORD, NEO4J_URI, NEO4J_USER
from neo4j import GraphDatabase
# funcion unicamente para limpizar la base de datos
def limpieza_bbdd(driver):
    query_limpieza="""
    MATCH (n) DETACH DELETE (n) 
    """
    driver.execute_query(query_limpieza, database_="neo4j")
    

# Funcion para impedir la repeticion de ids en los nodos wallets y exchanges
def preparar_esquema(driver):
    query_unicidad_wallet="""
    CREATE CONSTRAINT wallet_id_unico IF NOT EXISTS
    FOR (w:Wallet) REQUIRE w.id IS UNIQUE
    """
    driver.execute_query(query_unicidad_wallet, database_="neo4j")

    query_unicidad_exchange="""
    CREATE CONSTRAINT exchange_id_unico IF NOT EXISTS
    FOR (e:Exchange) REQUIRE e.id IS UNIQUE
    """
    driver.execute_query(query_unicidad_exchange,database_="neo4j")

    query_unicidad_timestamp="""
    CREATE INDEX transfiere_timestamp IF NOT EXISTS
    FOR ()-[r:TRANSFIERE]-()
    ON (r.timestamp)
    """
    driver.execute_query(query_unicidad_timestamp, database_="neo4j")

def conexion_neo4j():
    driver = GraphDatabase.driver(
        NEO4J_URI,
        auth=(NEO4J_USER, NEO4J_PASSWORD)
    )

    return driver