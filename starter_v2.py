import json
import sys

DISCOUNT_THRESHOLD = 420_000
DISCOUNT_RATE_NUM = 9
DISCOUNT_RATE_DEN = 100
DISCOUNT_CAP = 70_000
FREE_SHIPPING_THRESHOLD = 930_000
MIN_AMOUNT = 0
MAX_AMOUNT = 1_000_000_000


def is_valid_amount(value, lo=MIN_AMOUNT, hi=MAX_AMOUNT):
    if isinstance(value, bool):
        return False
    if not isinstance(value, int):
        return False
    return lo <= value <= hi


def solve(x):
    order_id = x.get('id')
    subtotal = x.get('subtotal')
    shipping = x.get('shipping')
    eligible = x.get('eligible')

    if not is_valid_amount(subtotal) or not is_valid_amount(shipping):
        return {'id': order_id, 'error': 'INVALID_INPUT'}

    if not is_valid_amount(eligible, hi=subtotal):
        return {'id': order_id, 'error': 'INVALID_INPUT'}

    # Discount is based on eligible (v2 change); free shipping and total below
    # still use the full subtotal, per spec.
    if eligible > DISCOUNT_THRESHOLD:
        automatic_discount = min((eligible * DISCOUNT_RATE_NUM) // DISCOUNT_RATE_DEN, DISCOUNT_CAP)
    else:
        automatic_discount = 0

    voucher_discount = 0

    if subtotal >= FREE_SHIPPING_THRESHOLD:
        out_shipping = 0
    else:
        out_shipping = shipping

    total = subtotal - automatic_discount - voucher_discount + out_shipping

    return {
        'id': order_id,
        'automatic_discount': automatic_discount,
        'voucher_discount': voucher_discount,
        'shipping': out_shipping,
        'total': total,
    }


if __name__ == '__main__':
    rows = json.load(open(sys.argv[1], encoding='utf-8')) if len(sys.argv) > 1 else json.load(sys.stdin)
    print(json.dumps([solve(x) for x in rows]))
