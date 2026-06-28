from tradeharness.application.kill_switch import get_kill_switch, set_kill_switch


def test_kill_switch_persists(store, audit):
    assert get_kill_switch(store) is False

    set_kill_switch(True, store, audit)

    assert get_kill_switch(store) is True

