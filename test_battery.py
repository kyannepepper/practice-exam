import pytest
from battery import Battery
from external_monitor import ExternalMonitor

@pytest.fixture
def battery():
    return Battery(100)

def describe_battery():

    def describe_get_charge():

        def it_returns_the_charge(battery):
            assert battery.getCharge() == 100

    def describe_get_capacity():

        def it_returns_the_capacity(battery):
            assert battery.getCapacity() == 100

    def describe_recharge():
        
        def it_gets_more_charged_after_charging(battery):
            battery.mCharge = 50
            result = battery.recharge(20) 
            assert result == True       
            assert battery.getCharge() == 70  

        def it_stops_at_capacity(battery):
            battery.mCharge = 90
            result = battery.recharge(50) 
            assert result == True       
            assert battery.getCharge() == 100  

        def it_doesn_t_get_more_charged_if_already_full(battery):
            battery.mCharge = 100
            result = battery.recharge(50) 
            assert result == False       
            assert battery.getCharge() == 100  

        def it_doesn_t_change_any_if_recharging_zero(battery):
            battery.mCharge = 10
            result = battery.recharge(0) 
            assert result == False       
            assert battery.getCharge() == 10  

        def it_doesn_t_change_any_if_recharging_negative(battery):
            battery.mCharge = 10
            result = battery.recharge(-10) 
            assert result == False       
            assert battery.getCharge() == 10  

    def describe_drain():

        def it_gets_less_charged_after_draining(battery):
            battery.mCharge = 50
            result = battery.drain(20) 
            assert result == True       
            assert battery.getCharge() == 30  

        def it_stops_at_zero(battery):
            battery.mCharge = 10
            result = battery.drain(50) 
            assert result == True       
            assert battery.getCharge() == 0  

        def it_doesn_t_get_less_charged_if_already_empty(battery):
            battery.mCharge = 0
            result = battery.drain(50) 
            assert result == False       
            assert battery.getCharge() == 0  

        def it_doesn_t_change_any_if_draining_zero(battery):
            battery.mCharge = 10
            result = battery.drain(0) 
            assert result == False       
            assert battery.getCharge() == 10  

        def it_doesn_t_change_any_if_draining_negative(battery):
            battery.mCharge = 10
            result = battery.drain(-10) 
            assert result == False       
            assert battery.getCharge() == 10



def describe_external_monitor():

    def it_notifies_external_monitor_when_battery_recharges(mocker):
        external_monitor = mocker.Mock(spec=ExternalMonitor)    
        external_monitor.notify_recharge.return_value = None  
        battery = Battery(100, external_monitor)  
        battery.mCharge = 50

        battery.recharge(20)

        external_monitor.notify_recharge.assert_called_once_with(70)

    def it_notifies_external_monitor_when_battery_drains(mocker):
        external_monitor = mocker.Mock(spec=ExternalMonitor)       
        external_monitor.notify_drain.return_value = None  
        battery = Battery(100, external_monitor)   
        battery.mCharge = 50

        battery.drain(20)

        external_monitor.notify_drain.assert_called_once_with(30)  

    def it_does_not_notify_external_monitor_if_recharge_fails(mocker):
        external_monitor = mocker.Mock(spec=ExternalMonitor)
        external_monitor.notify_recharge.return_value = None  
        battery = Battery(100, external_monitor)              
        battery.mCharge = 100

        battery.recharge(20)

        external_monitor.notify_recharge.assert_not_called()  

    def it_does_not_notify_external_monitor_if_drain_fails(mocker):
            external_monitor = mocker.Mock(spec=ExternalMonitor)
            external_monitor.notify_drain.return_value = None  
            battery = Battery(100, external_monitor)              
            battery.mCharge = 0
    
            battery.drain(20)
    
            external_monitor.notify_drain.assert_not_called()  

class Phone:
    def __init__(self, battery):
        self.battery = battery

    def isLow(self):
        return self.battery.getCharge() < 20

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

    def it_is_exactly_at_threshold(mocker):
        battery = mocker.Mock(spec=Battery)
        battery.getCharge.return_value = 20     # STUB: pretend the charge is 20
        phone = Phone(battery)

        assert phone.isLow() == False           # False because the stub said 20