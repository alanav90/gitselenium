from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.events import AbstractEventListener, EventFiringWebDriver
import time


class Escuta(AbstractEventListener):

    def before_navigate_to(self, url, driver):
        print(f"[ANTES] Navegando para: {url}")

    def after_navigate_back(self, driver):
        print("[DEPOIS] Voltou para a página anterior")

    def before_click(self, element, driver):
        print(f"[ANTES DO CLIQUE] Elemento: {element.tag_name}")


driver = webdriver.Chrome()
rap_browser = EventFiringWebDriver(driver, Escuta())

rap_browser.get("https://www.w3schools.com/python/")
time.sleep(3)

titulo = rap_browser.find_element(
    By.CSS_SELECTOR,
    "div.w3-col.l10.m12 > h1"
)

print("Título da Página:")
print(titulo.text)

paragrafos = rap_browser.find_elements(
    By.CSS_SELECTOR,
    "div.w3-col.l10.m12 p"
)

print("\nConteúdo extraído:\n")

for p in paragrafos[:5]:
    print(p.text)
    print("-----")

campo_busca = rap_browser.find_element(
    By.CSS_SELECTOR,
    "input[type='text']"
)

campo_busca.send_keys("variables")
campo_busca.send_keys(Keys.ENTER)

time.sleep(3)

rap_browser.back()
time.sleep(2)

rap_browser.quit()
