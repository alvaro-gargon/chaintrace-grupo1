from src.m1_ingesta_neo4j import preparar_esquema, limpieza_bbdd, conexion_neo4j


def main():
    driver = conexion_neo4j()
    try:
        driver.verify_connectivity()
        print("Conexion correcta")
        
        limpieza = input("Desea realizar la limpieza de la BBDD: (Y/N), (yes/no)")
        
        if limpieza.lower() == "y" or limpieza.lower() == "yes":
            limpieza_bbdd(driver)
            print("Limpieza de la BBDD realizada")
        else:
            print("No se ha realizado la limpieza de la BBDD")

        preparar_esquema(driver)
        print("Esquema preparado correctamente")
        
    except Exception as e:
        print(f"Error durante la ejecucion:{e}")
        raise
    finally:
        driver.close()

if __name__ ==  "__main__":
    main()