class Maksukortti:
    def __init__(self,saldo):
        self.saldo = saldo

    def osta(self,hinta):
        if self.saldo >= hinta:
            self.saldo = self.saldo-hinta


            kortti = Maksukortti(12.00)
            kortti.osta(12.80)
            print(kortti.saldo)