Добавь метод в CheckoutPage:

get_order_summary()

Он должен возвращать:
{
  "payment_info": str,
  "shipping_info": str,
  "tax": float,
  "total": float
}

Важно:
- корректно парсить числа
- убрать лишние символы ($)
