# Foundations (Day 1)

### Foundation 1: Microcontrollers, Python, and MicroPython

- For sensor-based and IoT prototype development
  - [What kinds of systems can be built with microcontrollers?](1-1-mcu-applications.md)
  - [Data handled and the basic structure of programs](1-2-data-and-program-structure.md)
  - [Microcontroller application development workflow](1-3-software-development-flow.md)
- Microcontroller basics
  - [Introduction to major microcontrollers (microcontroller boards)](1-4-board.md)
  - [Programming languages for microcontrollers](1-5-programming-languages.md)
    - [MicroPython/Python review](1-6-micropython-summary.md)
- Microcontroller board setup and connection
  - [Simple block diagram (Raspberry Pi Pico 2 W (RP2350))](1-7-rp2350-summary.md)
  - Raspberry Pi Pico 2 W (Pico2W) board overview
    - <https://micropython-docs-ja.readthedocs.io/ja/latest/rp2/quickref.html#quick-reference-for-the-rp2>
  - [How to supply power to the board](1-8-powersupply.md)
  - [How to install MicroPython on a microcontroller board](1-9-board-setup.md)
  - [Development environment setup, tools, and file transfer](1-10-programming-tools.md)
- MicroPython programming
  - [How to write programs](1-11-how-to-programming.md)
  - [Bottom-up programming using the REPL](1-12-repl-bottom-up.md)
  - Using libraries (installing modules with library-management tools)
    - [Features added to standard Python (CPython) for microcontroller program development, explained from both software and hardware perspectives](1-6-micropython-summary.md)

### Foundation 2: Basics of input/output and digital/analog (PWM)

- [LED blinking program (commonly called "L-chika") using GPIO](2-2-blink.md)
- Reference: [The simplest LED blinking program without wiring](2-3-simple-blink.md)
- [GPIO analog input / ADC / potentiometer input](2-4-analog-value.md)
- Representing analog values digitally: using PWM (Pulse Width Modulation)
  - [PWM overview and adjusting LED brightness with PWM (changing the duty cycle)](2-5-PWM.md)
  - [Controlling a servo motor with PWM (changing the duty cycle)](2-6-servo-control-by-PWM.md)
  - [Playing sound with PWM (changing the frequency)](2-7-beep-by-PWM.md)
  - Reference: [Controlling a motor with PWM and a motor driver (changing the duty cycle and output pins)](2-8-motor-control-by-PWM.md)
- Exercises: GPIO AD/DA conversion (choose from the exercises; not all are required)
  - [Adjust LED brightness with a potentiometer](2-5-PWM.md#%E3%83%9C%E3%83%AA%E3%83%A5%E3%83%BC%E3%83%A0%E3%81%AE%E5%9B%9E%E8%BB%A2%E3%81%AB%E5%90%88%E3%82%8F%E3%81%9B%E3%81%A6led%E3%81%AE%E6%98%8E%E3%82%8B%E3%81%95%E3%82%92%E5%A4%89%E3%81%88%E3%82%8B)
  - [Adjust the servo motor angle with a potentiometer](2-6-servo-control-by-PWM.md#%E3%83%9C%E3%83%AA%E3%83%A5%E3%83%BC%E3%83%A0%E3%81%AE%E5%9B%9E%E8%BB%A2%E3%81%AB%E5%90%88%E3%82%8F%E3%81%9B%E3%81%A6%E3%82%B5%E3%83%BC%E3%83%9C%E3%83%A2%E3%83%BC%E3%82%BF%E3%83%BC%E3%81%AE%E8%A7%92%E5%BA%A6%E3%82%92%E5%A4%89%E3%81%88%E3%82%8B)
  - [Adjust sound frequency with a potentiometer](2-7-beep-by-PWM.md#%E6%BC%94%E7%BF%92%E3%83%9C%E3%83%AA%E3%83%A5%E3%83%BC%E3%83%A0%E9%80%A3%E5%8B%95%E3%81%97%E3%81%A6%E9%9F%B3%E3%81%AE%E5%91%A8%E6%B3%A2%E6%95%B0%E3%82%92%E5%A4%89%E3%81%88%E3%82%8B)
  - Reference: DC motor control with a potentiometer and motor driver (overview only)
- Advanced: Representing analog values with a full-color LED (NeoPixel)
  - [Representing analog values digitally: using a full-color LED (NeoPixel)](2-9-NeoPixel.md)
  - Change NeoPixel colors with a potentiometer

### Foundation 3: Connecting peripherals and using devices

- Peripherals that can be connected to a microcontroller
  - [Introduction to sensors and how to use them (how to obtain data)](3-1-sensors.md)
- [Communication interfaces between a microcontroller and peripherals (I2C, SPI, UART)](3-2-serial-bus.md)
  - [About I2C](3-3-I2C-bus.md)
  - [About SPI](3-4-SPI-bus.md)
  - Drivers that make sensors and peripherals easy to control
- Input devices
  - Sensor connections (I2C bus) and methods for controlling devices (drivers)
    - [CO2 sensor (I2C connection)](3-6-CO2-sensor.md)
    - [Motion sensor (I2C connection)](3-7-motion-sensor.md)
    - [Distance sensor (digital 2-wire)](3-8-distance-sensor.md)
    - Reference: [Human presence sensor (digital 1-wire)](3-9-pir-sensor.md)
    - Reference: [GPS (UART connection)](3-10-GPS.md)
  - Reference: [CMOS image sensor (camera)](3-11-CMOS-camera.md)
- Output devices
  - [Character LCD (I2C connection)](3-20-LCD-display.md)
  - Reference: [Graphic display (SPI connection)](3-21-graphic-display.md)
  - Advanced: [Audio playback with a DAC (PCM5100A) (I2S connection)](3-31-sound-player-pcm5100a.md) (shared with Supplement 3)
  - Reference: [Audio playback with the M5StickC Plus Speaker2 Hat (DAC: MAX98357) (I2S connection)](3-32-sound-player-max98357.md)
- Storage devices
  - Advanced: [Using an SD card (SPI connection)](3-40-SD-card.md)
- Exercises: Sensor application examples (choose from the exercises; not all are required)
  - Display temperature, humidity, and other air-quality measurements on an LCD
  - [Display acceleration data from a motion sensor on an LCD](3-7-motion-sensor.md#%E6%BC%94%E7%BF%92%E3%83%A2%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%BB%E3%83%B3%E3%82%B5%E3%81%A7%E5%BE%97%E3%82%89%E3%82%8C%E3%81%9F%E5%8A%A0%E9%80%9F%E5%BA%A6%E3%82%92LCD%E3%81%AB%E8%A1%A8%E7%A4%BA)
  - [Display air-quality information on an LCD](3-6-CO2-sensor.md#%E6%BC%94%E7%BF%92lcd%E3%82%92%E4%BD%BF%E3%81%A3%E3%81%A6%E7%A9%BA%E6%B0%97%E8%B3%AA%E3%82%92%E8%A1%A8%E7%A4%BA)
  - [Display the distance to an obstacle on an LCD](3-8-distance-sensor.md#%E6%BC%94%E7%BF%92%E5%AF%BE%E8%B1%A1%E7%89%A9%E3%81%BE%E3%81%A7%E3%81%AE%E8%B7%9D%E9%9B%A2%E3%82%92%E6%B8%AC%E5%AE%9A%E3%81%97%E3%81%A6lcd%E3%81%AB%E8%A1%A8%E7%A4%BA)
    - Express the distance to an obstacle using both an LCD and sound
  - Adjust the frequency of playing sound based on the distance measured by a distance sensor ([digital theremin](https://github.com/foobarbazfred/Pico-MicroPython-Workshop/tree/main/examples/digital-theremin))

### Foundation 4: Internet connectivity, Web APIs, and MQTT

- [Application design patterns that take advantage of communication capabilities](4-1-design-pattern.md)
- [Internet connection (Wi-Fi) and NTP](4-2-WiFi-setup.md)
- Retrieve information by connecting to Web APIs
  - [Retrieve weather information for a specified location from a weather website](4-10-web-API.md)
  - [Various Web APIs for retrieving information](4-10-web-API.md#%E3%81%9D%E3%81%AE%E4%BB%96api%E6%83%85%E5%A0%B1%E3%82%92%E5%8F%96%E5%BE%97%E3%81%A7%E3%81%8D%E3%82%8B%EF%BD%81%EF%BD%90%EF%BD%89)
- Send and receive messages using MQTT
  - [Using an MQTT service](4-20-MQTT-service.md)
  - [Publishing MQTT messages](4-21-MQTT-publish.md)
  - [Subscribing to MQTT messages](4-22-MQTT-subscribe.md)
- [Using an IoT platform](4-30-IoT-PF.md)
- [Building a web server on Pico2W and displaying widgets in a browser](4-40-web-server.md) (shared with Supplement 3)
- Exercises: Prototyping Internet-based applications
  - Access a weather API, obtain weather information, display it on an LCD, and use a servo to indicate the weather (rain, cloudy, or sunny) or temperature
  - Remotely operate a Pico2W in another location (for example, use switches or a potentiometer to light an LED or NeoPixel on the remote board)
- Reference: Using IoT platforms and visualization
  - Upload data to an IoT platform and visualize measurement data

## Supplementary sessions if time permits

- Supplement 1: MicroPython performance, tuning, and resource management
  - [Performance concepts and approaches to performance improvement](sup-1-1-speed-of-emb-system.md)
  - [How to improve MicroPython execution performance](sup-1-2-mpy-perf.md)
  - [Performance differences between MicroPython and C](sup-1-3-mpy-vs-c-perf.md)
  - Heap memory management (careless use can cause a Memory Exception and interrupt the program or crash MicroPython). What is a safe maximum array size? (Limiting it to one-third of the heap memory size is generally safe. Why?)
- Supplement 2: PIO ... compensating for MicroPython's slowness with hardware
  - What are PIO (Programmable I/O), its purpose, and its uses?
  - [Internal structure](https://github.com/foobarbazfred/micropython/blob/main/rp2350_pio/README_ja.md)
  - [PIO learning path](https://github.com/foobarbazfred/learn-rp2350-pio/blob/main/how_to_learn_pio_ja.md)
  - How to use PIO
    - [Simple LED blinking and switch input](https://github.com/foobarbazfred/learn-rp2350-pio)
    - Combining PIO with DMA enables high-speed transfer of data streams
    - Reference: Capturing PDM-format MEMS microphone data into memory without loss
    - Reference: [Fast-button battle game for sharing information via MQTT](https://github.com/foobarbazfred/mqtt-rendaoh-2025)
    - Reference: [Using a MEMS microphone to capture dog-whistle sounds and trigger a switch (prototype)](https://github.com/foobarbazfred/micropython/blob/main/rp2040-pio/samples/dog-whistle-switch/dog-whistle-switch.py)
  - [PIO instruction set](https://github.com/foobarbazfred/micropython/blob/main/rp2350_pio/instruction_ja.md)
- Supplement 3: Making simple microcontrollers more visually engaging: display and input-device techniques
  - [Ways to visually display sensor data](sup-3-dataviewer.md)
    - [Dashboard using an IoT platform (ThingsBoard)](sup-3-1-dashboard-thigsboard.md)
    - [Dashboard using Node-RED](sup-3-2-dashboard-node-red.md)
    - [Building a web server on Pico2W and displaying widgets in a browser](4-40-web-server.md) (shared with Foundation 4)
    - [Creating an original dashboard with Python and NiceGUI](sup-3-4-dashboard-nicegui.md)
    - [Using Thonny's graph-display feature](sup-3-5-plot-by-Thonny.md)
  - Playing music and audio
    - Reference: Using a speech-synthesis LSI (capable of speaking over a UART connection)
      - [AquesTalk pico LSI speech-synthesis LSI](https://www.a-quest.com/products/aquestalkpicolsi.html)
    - Audio playback over I2S
      - [Audio playback with a DAC (PCM5100A) (I2S connection)](3-31-sound-player-pcm5100a.md) (shared with Foundation 4)
      - Reference: Store playback data on an SD card and, while reading it from the card, send it to a DAC over I2S (using uncompressed RAW formats such as WAV or PCM rather than MP3)
    - [Connecting to a digital TV via DVI and displaying graphics](https://github.com/foobarbazfred/micropython/tree/main/rp2350-hstx)
- Supplement 4: Integrating microcontrollers with cloud services
- Supplement 5: How to use AI technologies with microcontrollers
  - What AI technologies can be used?
  - How can they be used with microcontrollers?
    - [Using AI during development, including requirements analysis and prototyping](sup-5-1-AI-assisted-development.md)
    - [Developing applications that work with AI](sup-5-embedded_ai_ja.md)
      - Connecting a microcontroller to AI running in the cloud through a Web API
      - Embedding AI in a microcontroller (Edge AI: running a small pretrained model on the microcontroller)
      - Connecting microcontrollers to AI-enabled devices
        - Using AI cameras with image-recognition capabilities (such as HuskyLens)
        - [Programming education using AI cameras](https://github.com/TomoniCodeAcademy/AI-Camera) (controlling an AI camera from MicroPython on Lego hardware, including face recognition and line extraction)
      - Performing image recognition on a PC and sending the results to a microcontroller over MQTT (using Google's MediaPipe)
        - [Sample code that detects a hand in front of a PC camera, determines its position and open/closed state, and publishes the result over MQTT](https://github.com/foobarbazfred/Pico-MicroPython-Workshop/blob/main/5-Supplementary/AI-MQTT-hand)

※ `README_ja.md` is the master

#### Notes

- Items marked "Reference:" in the list are chapters that are provided for informational purposes because they have not been tested sufficiently or parts are not available for all participants. If an item has not been tested, it is marked as a reference even if a source repository or data sheet is available.
- Items marked "Advanced:" are chapters to be explained or used for exercises if time permits.
