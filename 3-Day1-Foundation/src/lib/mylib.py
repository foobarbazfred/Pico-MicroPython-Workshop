#
# mylib.py
#

#
# servo control function
#

# pulse width (ms)
DEGREE_0 = 0.5
DEGREE_180 = 2.4

PWM_FREQ_SERVO = 50  # 50Hz
MAX_VALUE = 0xffff
MAX_PULSE_WIDTH = 20 # max width : 20 ms in MAX_VALUE

def servo_rotate_horn(servo, degree):
    target_pulse_width = degree / 180 * (DEGREE_180 - DEGREE_0) + DEGREE_0
    servo.freq(PWM_FREQ_SERVO)  
    servo.duty_u16(int(target_pulse_width /MAX_PULSE_WIDTH * MAX_VALUE))

#
# function for controlling continuous rotation servo
#
CONT_SERVO_STOP = 1.5  # stop rotate 1.5ms 
CONT_SERVO_PULSE_OFFSET_MAX = 0.5 # pulse width: 1.0ms - 1.5ms(stop) - 2.0ms
CONT_SERVO_PULSE_OFFSET_BASE = 0.06  # rotate start shreshold 0.06ms
def servo_spin(servo, speed, is_reverse=False):
    if speed >= 0 and speed <= 0xFF:
        pass
    else:
        print('Error! spped is out of range')
        return None
    if speed == 0:
        pulse_offset = 0
    else:
        pulse_offset = CONT_SERVO_PULSE_OFFSET_BASE + (CONT_SERVO_PULSE_OFFSET_MAX - CONT_SERVO_PULSE_OFFSET_BASE) * speed / 0xff
    if set_reverse:
       pulse_width = CONT_SERVO_STOP + pulse_offset
    else:
       pulse_width = CONT_SERVO_STOP - pulse_offset 
    servo.freq(PWM_FREQ_SERVO)
    max_pulse_width = 1000 / PWM_FREQ_SERVO
    servo.duty_u16(int(pulse_width / max_pulse_width * MAX_VALUE))
