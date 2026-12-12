import threading


class Inventory:
    def __init__(self):
        self.stock = {"widget": 5}

    def reserve(self, sku, qty):
        if self.stock[sku] >= qty:
            self.stock[sku] -= qty
            return True
        return False


def reserve_many(inv, orders):
    threads = [threading.Thread(target=inv.reserve, args=("widget", q)) for q in orders]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
