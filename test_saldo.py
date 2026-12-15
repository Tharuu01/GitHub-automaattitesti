from maksukortti import Maksukortti
def test_saldo():
    kortti = Maksukortti(12.00)
    kortti.osta (12.80)

    assert kortti.saldo == 12.00
