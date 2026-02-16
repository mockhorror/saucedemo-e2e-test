# 🎯 Saucedemo E2E Автотест

**Автоматизированный тест покупки товара на демо-сайте saucedemo.com**


## ✅ Что проверяет тест

1. **Авторизация**: `standard_user` / `secret_sauce`
2. **Добавление товара**: Sauce Labs Bolt T-Shirt в корзину  
3. **Оформление заказа**: Anna Mock, Moscow
4. **Успешная покупка**: "Thank you for your order!"

## 🚀 Быстрый запуск (3 команды)

```bash
pip install -r requirements.txt
playwright install chromium
python e2etest.py
```

## Ожидаемый результат 
1️⃣ Переходим на сайт   
2️⃣ Заполняем логин     
3️⃣ Товар в корзину     
4️⃣ Checkout    
5️⃣ Проверяем успех     
✅ ПОКУПКА УСПЕШНА!  
🏁 СКРИПТ ЗАВЕРШЕН
