# Week of 8/31
- RFA was worked on and submitted for running state indicator for AI agents with NFC selection

# Week of 9/7
- CAD assignment completed independently
- First group meeting with all 3 group members, overview of basic project design, main point of discussion was over the display mechanism
- The initial idea was to use a mechanism that lifted the NFC cards, but this would be harder to implement and wouldn't be very visually striking
- Other ideas included colored sticks, a hexagonal prism, and using a flip clock
- Flip clock was ultimately settled on since it had good balance of complexity, visibility, and visually appealing design
- For the flip clock design, we decided on stepper motors since they are inexpensive, and have precise and relatively simple control for moving a pre-defined amount which we need to turn the flip clock

# Week of 9/14
- Worked on soldering assignment as a group, board was soldered with no issues (only minor issue was having to clear some solder paste because some of the MCU pins were shorting), code tested and demo completed
- Worked on project proposal with changes discussed earlier (namely the flip clock display and powering using USB-C)

# Week of 9/21
- Worked on team contract, made sure everyone was in agreement on rules and expectations
- Component research done, main decisions needed to be made on which mcu, which motors, which nfc cards, and which hall effect sensors
- Ultimately decided on the STM32G431 mcu primarily because of its motor control capabilities, which would be useful for our stepper motors
- for motors, we selected the 28BYJ-48 because they are cheap and readily available with simple control and they fit within our USB power limitations
- They have a supply voltage rating of 5 volts (which the USB-C power provides) and coil resistance of around 50 ohms, thus 0.1 amps current and about 0.5 W of power, so even with 3 this does not come close to reaching the 15 Watt power limit
- While not discussed initially, hall effect sensors were added to the design in order to have a detectable reset point that the flip clock could return to if restarted. A small magnet would be added to the flip clock to be detected
- PCB design worked on with NFC, power, motor, and hall effect sensor subsystems with ChatGPT assistance, board was looked over manually to ensure proper datasheet specifications, pin placements, and no routing errors
- Main issue observed was incorrect trace widths, they were all a uniform incorrect width, so this was modified to have 0.25 mm signal traces, 1 mm non mcu power traces, and 0.5 mm mcu power traces. Length of signal traces was shortened if possible to prevent timing issues on clock-based signals

# Week of 9/28
- final selections for PCB design were done mainly for the power subsystem, linear regulator used to step down to 3.3 V for logic signals due to low noise and efficiency not being as much of a concern for these low voltage levels
- PCB review done with TA, design was overall approved, PCB ordered for first round
- Design document was made, including details on component selections done in the previous weeks as well as the hall effect subsystem

# Week of 10/5
- This week, we worked on obtaining components needed for the PCB design
- We first focused on anything that we had on hand or could easily get from the supply center
- Everything else we worked on ordering online through Digikey or on Amazon
- Design review was held
- Initial work was done on flip clock design
- [Link to template](https://www.printables.com/model/69603-split-flap-counter-fully-printable )
- Initial prototype based on this template
- Modifications made to allow a motor shaft to be inserted
- Separate cards that did not have numbers
- Attempted to print using in lab printers but one of the printers and issues and the print failed but trying again on the other printer gave a successful print
- Components started arriving including motors, NFC readers, and mcus so these components were connected using a breadboard and tested individually
- Motors were tested with flip clock prototype and were able to turn the display at a reasonable speed
- Power consumption was measured and found to match with what was expected
- NFC module also worked successfully and was able to read the NFC cards

# Week of 10/12
- Breadboard demo was done with the motor and NFC subsystems that were tested in the previous week
- New PCB design was created and submitted which included a voice control module
- [worked on case dimensions](https://github.com/ziyanzeng/agentdock-hardware/blob/main/notebooks/kevin/case-dimensions.jpeg)
# Week of 10/19
- Initial soldering work done on board, mcu and header pins soldered, more surface mount components needed to be ordered or sourced from the supply center

# Week of 10/26
- A large amount of the soldering work was completed, including all of the ICs and many of the resistors and capacitors, some of the more specific capacitance/resistance values still had to be ordered (such as 249K, 374K, 464R resistance values)
- These extra component orders were made from Digikey

# Week of 11/2
- Progress Demo was completed where we showed our PCB with all of the currently soldered components and the previous breadboard demos to show functioning subsystems

# Week of 11/9
- Final Digikey components came after a delay and were soldered onto the board
- LED components for motor drive were forgotten Digikey order, luckily the supply center had the ones we needed so an order was put in 

# Week of 11/16
- LED components arrived and were soldered onto the board, board was complete at this point and every solder connection was checked for good contact and no shorting

# Week of 11/30 
- PCB with voice control arrived but it was too close to the final demo so the version 1 board was stuck with
- Testing of board, motor subsystem was initially not working and testing revealed a connection issue with Vbus Sense which was found to be the trace from R46 to U13 which seemed to be damaged, this was fixed by soldering a wire between the contacts, the motor subsystem worked after this
- The NFC subsystem also had a similar issue which was found to be the trace from U8 to C28, which was reading high resistance (130 kohms), this was once again fixed with a wire between the contacts and the NFC subsystem then worked as expected
- Hall effect modules were not functioning as they were always reading 1.44 V and not dropping when a magnet was placed near them, did not have time to fix the issue but we suspected that some of the pins had not been routed correctly
- During final demo, a capacitor had broken off the NFC module which caused the NFC reader to no longer function, this was not noticed until after the demo
- For the final video, the NFC module was replaced and the system was able to work again and successfully scan in agent sessions using the NFC cards, and the flip clock display would successfully update to the current state based on the state of agents running in codex