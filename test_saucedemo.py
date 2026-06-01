from utils.helpers import login 
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#Automatización de login
def login(driver, username, password):
    wait = WebDriverWait(driver , 10)
    driver.get("https://www.saucedemo.com/")

    wait.until(
        EC.presence_of_element_located((By.ID, "user-name"))
    ).send_keys(username)

    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()

def test_login(driver):
    login(driver , "standard_user" , "secret_sauce")

    assert "inventory.html" in driver.current_url

    assert driver.title == "Swag Labs"
    
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"
    
    
#Navegación y validación de catálogo
def test_catalogo_productos(driver):
    login(driver, "standard_user" , "secret_sauce")

    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"

    menu = driver.find_element(By.ID, "react-burger-menu-btn")
    assert menu.is_displayed()

    filtros = driver.find_element(By.CSS_SELECTOR, "[data-test='product-sort-container']")


    #validar productos
    productos = driver.find_elements(By.CSS_SELECTOR, "[data-test='inventory-item']")

    assert len(productos) > 0
    nombre = productos[0].find_element(By.CLASS_NAME, "inventory_item_name ").text
    assert nombre == "Sauce Labs Backpack"


#Interacción con productos
def test_agregar_al_carrito(driver):
    login(driver, "standard_user" , "secret_sauce")
    wait = WebDriverWait(driver , 10)

    nombre_producto = driver.find_element(By.CLASS_NAME, "inventory_item_name ").text

    #agregar producto
    bnt_add = wait.until(
        EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'Add to cart')]"))
    )
    bnt_add.click()

    #verificar que el carrito cuente productos
    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert badge.text == "1"

    #ir al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # validar productos
    producto_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert producto_carrito == nombre_producto



