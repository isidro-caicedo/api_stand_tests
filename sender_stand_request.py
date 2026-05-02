import configuration
import requests
import data

# Definimos la función que recibe la lista de IDs
def post_products_kits(products_ids):
    # Usamos POST para enviar la lista al servidor
    return requests.post(configuration.URL_SERVICE + configuration.PRODUCTS_KITS_PATH,
                         json=products_ids,
                         headers=data.headers)

# Ejecutamos la búsqueda usando los datos de nuestro archivo data.py


# Mostramos el resultado
