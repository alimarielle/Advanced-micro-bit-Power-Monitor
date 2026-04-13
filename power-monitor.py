# --- Configuration & Variables ---
mode = 0                # 0: Live Graph, 1: Peak Value, 2: Raw Analog, 3: Avg Power
peak_current = 0        # Stores the highest current recorded
current_ma = 0          # Current reading in milliamps
readings_list = [0, 0, 0, 0, 0] # Buffer for moving average
LIMIT_THRESHOLD = 800   # Safety limit for the alarm

# --- Mode Selector ---
def on_button_pressed_a():
    global mode
    mode = (mode + 1) % 4 # Cycle through 4 distinct modes
    basic.clear_screen()
    basic.show_number(mode) # Briefly show current mode ID
    basic.pause(500)
input.on_button_pressed(Button.A, on_button_pressed_a)

# --- Memory Reset ---
def on_button_pressed_b():
    global peak_current
    peak_current = 0
    basic.show_icon(IconNames.YES) # Visual confirmation of reset
    basic.clear_screen()
input.on_button_pressed(Button.B, on_button_pressed_b)

# --- Main Processing Loop ---
def on_forever():
    global current_ma, peak_current, readings_list
    
    # 1. Data Acquisition
    current_ma = fwdSensors.current1.current()
    raw_analog = pins.analog_read_pin(AnalogPin.P0)
    
    # 2. Update Peak Record
    if current_ma > peak_current:
        peak_current = current_ma
    
    # 3. Simple Moving Average (Complexity addition)
    # This smooths out "noisy" spikes in electrical readings
    readings_list.remove_at(0)
    readings_list.append(current_ma)
    avg_total = 0
    for val in readings_list:
        avg_total += val
    moving_avg = avg_total / len(readings_list)

    # 4. Safety Logic (Complexity addition)
    if current_ma > LIMIT_THRESHOLD:
        # Flash an 'X' and beep if current is dangerously high
        basic.show_icon(IconNames.NO)
        music.play_tone(Note.C, music.beat(BeatFraction.WHOLE))
    
    # 5. Multi-Mode Display Logic
    else:
        if mode == 0:
            # Mode 0: Real-time Bar Graph
            led.plot_bar_graph(current_ma, 1000)
        elif mode == 1:
            # Mode 1: Display Peak Memory
            basic.show_string("P:" + str(peak_current))
        elif mode == 2:
            # Mode 2: Raw Sensor Data (Troubleshooting)
            basic.show_string("R:" + str(raw_analog))
        else:
            # Mode 3: Display the Smoothed Average
            basic.show_string("A:" + str(moving_avg))
    
    basic.pause(200) # Faster response time than original code

basic.forever(on_forever)
