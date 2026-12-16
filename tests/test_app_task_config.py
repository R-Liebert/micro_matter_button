"""Tests verifying firmware configuration for reset hold, low-battery LED, and temp threshold."""

from pathlib import Path
import re

REPO_ROOT = Path(__file__).resolve().parent.parent
APP_TASK_CPP = REPO_ROOT / "src" / "app_task.cpp"
PRJ_CONF = REPO_ROOT / "prj.conf"
DTS_25015 = REPO_ROOT / "boards" / "holyiot" / "holyiot_25015" / "holyiot_25015_nrf54l15_cpuapp.dts"


def test_factory_reset_hold_is_30_seconds() -> None:
    """Verify factory reset warning is 27s and trigger is 30s."""
    text = APP_TASK_CPP.read_text(encoding="utf-8")
    assert "kFactoryResetWarningMs = 27000;" in text
    assert "kFactoryResetTriggerMs = 30000;" in text


def test_low_battery_led_and_12h_poll_configured() -> None:
    """Verify 12-hour battery poll, 2.4V threshold, 10s red flash, and ADC enabled."""
    text = APP_TASK_CPP.read_text(encoding="utf-8")
    assert "kLowBatteryBlinkOnMs = 50;" in text
    assert "kLowBatteryBlinkOffMs = 9950;" in text
    assert "kBatteryPollIntervalMs = 12 * 60 * 60 * 1000;" in text
    assert "kLowBatteryThresholdMv = 2400;" in text
    assert "LedState::LowBatteryBlink" in text
    assert "CONFIG_ADC=y" in PRJ_CONF.read_text(encoding="utf-8")
    assert re.search(r"&adc\s*\{\s*status\s*=\s*\"okay\";\s*\};", DTS_25015.read_text(encoding="utf-8"))


def test_temperature_report_threshold_is_0_2_celsius() -> None:
    """Verify temperature is only reported when change is >= 0.20 C (20 centi-C)."""
    text = APP_TASK_CPP.read_text(encoding="utf-8")
    assert "kTempReportThresholdCentiC = 20;" in text
    assert "std::abs(temp_matter - sLastReportedTemp) >= kTempReportThresholdCentiC" in text


def test_humidity_report_threshold_is_1_percent() -> None:
    """Verify humidity is only reported when change is >= 1.00 % RH (100 centi-%)."""
    text = APP_TASK_CPP.read_text(encoding="utf-8")
    assert "kHumReportThresholdCentiPct = 100;" in text
    assert "kHumReportThresholdCentiPct" in text
    assert "sLastReportedHum" in text
