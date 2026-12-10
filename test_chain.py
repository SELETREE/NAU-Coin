import time, pytest
from chain import *
from wallet import make_tx, raw_pub, Ed25519PrivateKey

KEY = Ed25519PrivateKey.generate()
ME, YOU = address(raw_pub(KEY)), address(bytes(32))

def new_chain(): return Chain({"seed": "test", "timestamp": int(time.time()) - 1000, "difficulty": 1})

def test_genesis_is_zero():
    c = new_chain()
    assert c.state.supply == 0 and c.state.bal == {} and subsidy(0) == 0

def test_blocks_pay_1_25():
    c = new_chain()
    for n in (1, 2, 3):
        assert c.add(c.candidate(ME, []))
        assert c.state.bal[ME] == c.state.supply == n * 125_000_000

@pytest.mark.parametrize("height,units", [
    (1, 125_000_000), (HALVING, 125_000_000),            # era 1: 1.25
    (HALVING + 1, 62_500_000), (2 * HALVING, 62_500_000),  # era 2: 0.625
    (2 * HALVING + 1, 31_250_000),                        # era 3: 0.3125
    (HALVING * 27 + 1, 0), (HALVING * 100, 0)])           # reward reaches 0
def test_halving_schedule(height, units):
    assert subsidy(height) == units
    s = State(); s.bal[ME] = 10 * COIN
    s.supply = sum(subsidy(h) for h in range(1, 4)) if height < 4 else 0
    s.apply(height, YOU, [make_tx(KEY, "x", ME, COIN, MIN_FEE, 0)], "x")
    assert s.bal[YOU] == units + MIN_FEE   # miner gets subsidy plus fees only

def test_total_supply_never_exceeds_21_million():
    total = sum(HALVING * (INITIAL_REWARD >> k) for k in range(64))
    assert total <= MAX_SUPPLY == 21_000_000 * COIN
    assert MAX_SUPPLY - total < 5 * COIN   # tiny rounding gap, like Bitcoin's

def test_transfer_replay_and_low_fee():
    c = new_chain(); c.add(c.candidate(ME, []))
    tx = make_tx(KEY, c.id, YOU, 1 * COIN, MIN_FEE, 0)
    c.add(c.candidate(ME, [tx]))
    assert c.state.bal[YOU] == COIN
    for bad in (tx, make_tx(KEY, c.id, YOU, COIN, MIN_FEE - 1, 1), {**tx, "nonce": 1}):
        with pytest.raises(ValueError): c.state.apply(3, ME, [bad], c.id)

def test_address_format():
    assert ME.startswith("nau1") and valid_address(ME) and not valid_address(ME[4:])

def test_heavier_branch_wins():
    a, b = new_chain(), new_chain()
    b.genesis, b.id = a.genesis, a.id
    b.blocks, b.main = {a.id: dict(a.blocks[a.id])}, [a.id]
    a.add(a.candidate(ME, []))
    branch = []
    for _ in range(3):
        branch.append(b.candidate(YOU, [])); b.add(branch[-1])
    for block in branch: a.add(block)
    assert a.tip == b.tip and a.state.bal.get(ME, 0) == 0 and a.state.supply == 3 * subsidy(1)

def test_invalid_branch_is_discarded():
    c = new_chain()
    bad = c.candidate(ME, [make_tx(KEY, c.id, YOU, COIN, MIN_FEE, 0)])
    with pytest.raises(ValueError): c.add(bad)
    assert c.tip == c.id and c.state.supply == 0 and len(c.blocks) == 1
