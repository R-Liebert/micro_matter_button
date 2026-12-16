/*
 * Copyright (c) 2022 Nordic Semiconductor ASA
 *
 * SPDX-License-Identifier: LicenseRef-Nordic-5-Clause
 */

#pragma once

#include "board/board.h"
#include "rotary_dimmer.h"

#include <platform/CHIPDeviceLayer.h>
#include <zephyr/drivers/sensor.h>

struct k_timer;
struct Identify;

class AppTask {
public:
	static AppTask &Instance()
	{
		static AppTask sAppTask;
		return sAppTask;
	};

	CHIP_ERROR StartApp();

	void UpdateClusterState();
	static void UpdateStatusLed();

private:
	enum Timer : uint8_t {
		/* Accelerometer rotational dimming */
		SingleTap,
		AccelPoll,
		AccelSleep,
		/* GPIO long-press dimming */
		DimmerTrigger,
		Dimmer,
		/* Generic switch long-press */
		LongPressDetect,
		/* All modes: factory reset */
		FactoryWarning,
		FactoryReset,
		/* All modes: commissioning LED */
		StatusLedBlink,
		/* 25015 only: environmental sensor poll */
		SensorPoll,
		/* All modes: periodic battery voltage check (12h) */
		BatteryPoll,
	};

	CHIP_ERROR Init();

	static void TimerEventHandler(const Timer &event);
	static void ButtonEventHandler(Nrf::ButtonState state, Nrf::ButtonMask hasChanged);

	static void EnterAccelIdleMode();
	static void StartAccelDimming();
	static void EmitRotationStep(const RotaryUpdate &update);
	static void AccelPollEventHandler();
	static void SensorUpdateEventHandler();

	static void StartTimer(Timer, uint32_t);
	static void CancelTimer(Timer);
	static void UserTimerTimeoutCallback(k_timer *timer);

	static void MatterEventHandler(const chip::DeviceLayer::ChipDeviceEvent *event, intptr_t arg);
};
