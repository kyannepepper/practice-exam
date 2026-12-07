# ============================================================
# PART 1: UNIT TEST SUITE (35%)
# Tools: pytest, pytest-describe, pytest-spec, pytest-mock
# Tests one class by itself. Fakes (stubs and mocks) stand in
# for anything outside the class.
#
#   describe_battery           = no test doubles, just asserts
#   describe_external_monitor  = MOCKS (check how the fake was called)
#   describe_phone             = STUBS (choose what the fake returns)
#
# Run: python -m pytest test_battery.py --spec
# ============================================================

import pytest
# from <file name without .py> import <ClassName>
from battery import Battery
from external_monitor import ExternalMonitor

# FIXTURE: makes a fresh battery for every test, so tests can't affect each other.
# A test gets it by putting "battery" in its parentheses.
@pytest.fixture
def battery():
    return Battery(100)

# describe_ functions group the tests. The functions inside are the tests.
def describe_battery():

    def describe_get_charge():

        def it_returns_the_charge(battery):
            assert battery.getCharge() == 100

    def describe_get_capacity():

        def it_returns_the_capacity(battery):
            assert battery.getCapacity() == 100

    # recharge works only if: amount > 0 AND charge < capacity
    # Five cases: normal, past the limit, already at the limit, zero, negative
    def describe_recharge():
        
        # NORMAL: end in the middle (70), not at 100. A broken recharge that always
        # fills the battery would pass a test that expects 100.
        def it_gets_more_charged_after_charging(battery):
            # ARRANGE: set the starting state. Use the exact name from __init__.
            # A misspelled name gives no error, it just does nothing!
            battery.mCharge = 50
            # ACT: call the method once
            result = battery.recharge(20) 
            # ASSERT: check the return value AND what changed
            assert result == True       
            assert battery.getCharge() == 70  

        # PAST THE LIMIT: 90 + 50 stops at 100. Still True, because it did recharge.
        def it_stops_at_capacity(battery):
            battery.mCharge = 90
            result = battery.recharge(50) 
            assert result == True       
            assert battery.getCharge() == 100  

        # AT THE LIMIT: already full, so False and nothing changes
        def it_doesn_t_get_more_charged_if_already_full(battery):
            battery.mCharge = 100
            result = battery.recharge(50) 
            assert result == False       
            assert battery.getCharge() == 100  

        # ZERO: start at 10, not full, so the amount is the only reason it can fail
        def it_doesn_t_change_any_if_recharging_zero(battery):
            battery.mCharge = 10
            result = battery.recharge(0) 
            assert result == False       
            assert battery.getCharge() == 10  

        # NEGATIVE: same idea as zero
        def it_doesn_t_change_any_if_recharging_negative(battery):
            battery.mCharge = 10
            result = battery.recharge(-10) 
            assert result == False       
            assert battery.getCharge() == 10  

    # drain works only if: amount > 0 AND charge > 0
    # Same five cases as recharge, but the limit is 0
    def describe_drain():

        # NORMAL: end in the middle (30), not at 0
        def it_gets_less_charged_after_draining(battery):
            battery.mCharge = 50
            result = battery.drain(20) 
            assert result == True       
            assert battery.getCharge() == 30  

        # PAST THE LIMIT: 10 - 50 stops at 0. Still True, because it did drain.
        def it_stops_at_zero(battery):
            battery.mCharge = 10
            result = battery.drain(50) 
            assert result == True       
            assert battery.getCharge() == 0  

        # AT THE LIMIT: already empty, so False and nothing changes
        def it_doesn_t_get_less_charged_if_already_empty(battery):
            battery.mCharge = 0
            result = battery.drain(50) 
            assert result == False       
            assert battery.getCharge() == 0  

        # ZERO: start at 10, not empty, so the amount is the only reason it can fail
        def it_doesn_t_change_any_if_draining_zero(battery):
            battery.mCharge = 10
            result = battery.drain(0) 
            assert result == False       
            assert battery.getCharge() == 10  

        # NEGATIVE: a negative drain must not add charge
        def it_doesn_t_change_any_if_draining_negative(battery):
            battery.mCharge = 10
            result = battery.drain(-10) 
            assert result == False       
            assert battery.getCharge() == 10



# MOCKS: check HOW the fake was called.
# The real monitor writes to a log file, so use a fake one.
# "mocker" comes from pytest-mock. Put it in the parentheses, no import needed.
# Don't use the battery fixture here, because that battery has no monitor.
def describe_external_monitor():

    # SUCCESS: the monitor should be told
    def it_notifies_external_monitor_when_battery_recharges(mocker):
        # Make the fake. spec = only allow methods the real class has (catches typos).
        external_monitor = mocker.Mock(spec=ExternalMonitor)    
        external_monitor.notify_recharge.return_value = None  
        # Give the fake to the battery
        battery = Battery(100, external_monitor)  
        battery.mCharge = 50

        battery.recharge(20)

        # MOCK CHECK: called once, with the NEW CHARGE (70), not the amount (20)
        external_monitor.notify_recharge.assert_called_once_with(70)

    # SUCCESS: 50 - 20 = 30, so the monitor should be told 30
    def it_notifies_external_monitor_when_battery_drains(mocker):
        external_monitor = mocker.Mock(spec=ExternalMonitor)       
        external_monitor.notify_drain.return_value = None  
        battery = Battery(100, external_monitor)   
        battery.mCharge = 50

        battery.drain(20)

        external_monitor.notify_drain.assert_called_once_with(30)  

    # FAILURE: already full, so the monitor should NOT be told
    def it_does_not_notify_external_monitor_if_recharge_fails(mocker):
        external_monitor = mocker.Mock(spec=ExternalMonitor)
        external_monitor.notify_recharge.return_value = None  
        battery = Battery(100, external_monitor)              
        battery.mCharge = 100

        battery.recharge(20)

        # MOCK CHECK: never called. Needs the () or it checks nothing!
        external_monitor.notify_recharge.assert_not_called()  

    # FAILURE: already empty, so the monitor should NOT be told
    def it_does_not_notify_external_monitor_if_drain_fails(mocker):
            external_monitor = mocker.Mock(spec=ExternalMonitor)
            external_monitor.notify_drain.return_value = None  
            battery = Battery(100, external_monitor)              
            battery.mCharge = 0
    
            battery.drain(20)
    
            external_monitor.notify_drain.assert_not_called()  

# Made-up class, just for practicing stubs. It USES a battery.
class Phone:
    def __init__(self, battery):
        self.battery = battery

    def isLow(self):
        return self.battery.getCharge() < 20

# STUBS: choose WHAT the fake returns, to force the result I want.
#   1. Make a fake       battery = mocker.Mock(spec=Battery)
#   2. Choose its answer battery.getCharge.return_value = 5   (no () after getCharge!)
#   3. Give it to the code I'm testing   phone = Phone(battery)
def describe_phone():

    def it_is_low_when_charge_is_5(mocker):
        battery = mocker.Mock(spec=Battery)
        battery.getCharge.return_value = 5     # STUB: pretend the charge is 5
        phone = Phone(battery)

        assert phone.isLow() == True           # True because the stub said 5

    def it_is_not_low_when_charge_is_25(mocker):
        battery = mocker.Mock(spec=Battery)
        battery.getCharge.return_value = 25     # STUB: pretend the charge is 25
        phone = Phone(battery)

        assert phone.isLow() == False           # False because the stub said 25

    # EDGE CASE: 20 < 20 is False, so exactly 20 is not low
    def it_is_exactly_at_threshold(mocker):
        battery = mocker.Mock(spec=Battery)
        battery.getCharge.return_value = 20     # STUB: pretend the charge is 20
        phone = Phone(battery)

        assert phone.isLow() == False           # False because the stub said 20