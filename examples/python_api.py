from munbyn_itpp130b import Label, TSPLGenerator, USBTransport


label = Label.shipping_4x6()
tspl = TSPLGenerator(label).from_image("experiments/fixtures/black-rect.pbm")

# Use a file/device path that exists on your Linux print host.
USBTransport("/dev/usb/lp0").send(tspl)
