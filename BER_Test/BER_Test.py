#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: Viterbi Bit Error Test
# GNU Radio version: 3.10.12.0

from PyQt5 import Qt
from gnuradio import qtgui
from gnuradio import Viterbi_Project
from gnuradio import analog
from gnuradio import blocks
import numpy
from gnuradio import gr
from gnuradio.filter import firdes
from gnuradio.fft import window
import sys
import signal
from PyQt5 import Qt
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
import sip
import threading



class BER_Test(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "Viterbi Bit Error Test", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("Viterbi Bit Error Test")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except BaseException as exc:
            print(f"Qt GUI: Could not set Icon: {str(exc)}", file=sys.stderr)
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("gnuradio/flowgraphs", "BER_Test")

        try:
            geometry = self.settings.value("geometry")
            if geometry:
                self.restoreGeometry(geometry)
        except BaseException as exc:
            print(f"Qt GUI: Could not restore geometry: {str(exc)}", file=sys.stderr)
        self.flowgraph_started = threading.Event()

        ##################################################
        # Variables
        ##################################################
        self.samp_rate = samp_rate = 10000
        self.num_curves = num_curves = 1
        self.esno = esno = [0.5*item for item in [0.5,1,1.5,2,2.5,3,3.5,4]]

        ##################################################
        # Blocks
        ##################################################

        self.qtgui_bercurve_sink_0 = qtgui.ber_sink_b(
            numpy.arange(0.0, 4.0, .5), #range of esnos
            1, #number of curves
            100, #ensure at least
            (-7.0), #cutoff
            ["QPSK Viterbi (7,1/2)"], #indiv. curve names
            None # parent
        )
        self.qtgui_bercurve_sink_0.set_update_time(0.10)
        self.qtgui_bercurve_sink_0.set_y_axis((-10), 0)
        self.qtgui_bercurve_sink_0.set_x_axis(numpy.arange(0.0, 4.0, .5)[0], numpy.arange(0.0, 4.0, .5)[-1])

        labels = ['QPSK Viterbi (7,1/2) AWGN', '', '', '', '',
            '', '', '', '', '']
        widths = [2, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["red", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "blue"]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_bercurve_sink_0.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_bercurve_sink_0.set_line_label(i, labels[i])
            self.qtgui_bercurve_sink_0.set_line_width(i, widths[i])
            self.qtgui_bercurve_sink_0.set_line_color(i, colors[i])
            self.qtgui_bercurve_sink_0.set_line_style(i, styles[i])
            self.qtgui_bercurve_sink_0.set_line_marker(i, markers[i])
            self.qtgui_bercurve_sink_0.set_line_alpha(i, alphas[i])

        self._qtgui_bercurve_sink_0_win = sip.wrapinstance(self.qtgui_bercurve_sink_0.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_bercurve_sink_0_win)
        self.blocks_throttle2_0_2 = blocks.throttle( gr.sizeof_gr_complex*1, samp_rate, True, 0 if "time" == "auto" else max( int(float(1) * samp_rate) if "time" == "time" else int(1), 1) )
        self.blocks_throttle2_0_1_0 = blocks.throttle( gr.sizeof_gr_complex*1, samp_rate, True, 0 if "time" == "auto" else max( int(float(1) * samp_rate) if "time" == "time" else int(1), 1) )
        self.blocks_throttle2_0_1 = blocks.throttle( gr.sizeof_gr_complex*1, samp_rate, True, 0 if "time" == "auto" else max( int(float(1) * samp_rate) if "time" == "time" else int(1), 1) )
        self.blocks_throttle2_0_0_1 = blocks.throttle( gr.sizeof_gr_complex*1, samp_rate, True, 0 if "time" == "auto" else max( int(float(1) * samp_rate) if "time" == "time" else int(1), 1) )
        self.blocks_throttle2_0_0_0_0 = blocks.throttle( gr.sizeof_gr_complex*1, samp_rate, True, 0 if "time" == "auto" else max( int(float(1) * samp_rate) if "time" == "time" else int(1), 1) )
        self.blocks_throttle2_0_0_0 = blocks.throttle( gr.sizeof_gr_complex*1, samp_rate, True, 0 if "time" == "auto" else max( int(float(1) * samp_rate) if "time" == "time" else int(1), 1) )
        self.blocks_throttle2_0_0 = blocks.throttle( gr.sizeof_gr_complex*1, samp_rate, True, 0 if "time" == "auto" else max( int(float(1) * samp_rate) if "time" == "time" else int(1), 1) )
        self.blocks_throttle2_0 = blocks.throttle( gr.sizeof_gr_complex*1, samp_rate, True, 0 if "time" == "auto" else max( int(float(1) * samp_rate) if "time" == "time" else int(1), 1) )
        self.blocks_delay_0 = blocks.delay(gr.sizeof_char*1, 3)
        self.blocks_add_xx_0_2 = blocks.add_vcc(1)
        self.blocks_add_xx_0_1_0 = blocks.add_vcc(1)
        self.blocks_add_xx_0_1 = blocks.add_vcc(1)
        self.blocks_add_xx_0_0_1 = blocks.add_vcc(1)
        self.blocks_add_xx_0_0_0_0 = blocks.add_vcc(1)
        self.blocks_add_xx_0_0_0 = blocks.add_vcc(1)
        self.blocks_add_xx_0_0 = blocks.add_vcc(1)
        self.blocks_add_xx_0 = blocks.add_vcc(1)
        self.analog_random_source_x_0 = blocks.vector_source_b(list(map(int, numpy.random.randint(0, 255, 1000))), True)
        self.analog_noise_source_x_0_2 = analog.noise_source_c(analog.GR_GAUSSIAN, (2/(10**(esno[1]/10))), 0)
        self.analog_noise_source_x_0_1_0 = analog.noise_source_c(analog.GR_GAUSSIAN, (2/(10**(esno[5]/10))), 0)
        self.analog_noise_source_x_0_1 = analog.noise_source_c(analog.GR_GAUSSIAN, (2/(10**(esno[4]/10))), 0)
        self.analog_noise_source_x_0_0_1 = analog.noise_source_c(analog.GR_GAUSSIAN, (2/(10**(esno[3]/10))), 0)
        self.analog_noise_source_x_0_0_0_0 = analog.noise_source_c(analog.GR_GAUSSIAN, (2/(10**(esno[7]/10))), 0)
        self.analog_noise_source_x_0_0_0 = analog.noise_source_c(analog.GR_GAUSSIAN, (2/(10**(esno[6]/10))), 0)
        self.analog_noise_source_x_0_0 = analog.noise_source_c(analog.GR_GAUSSIAN, (2/(10**(esno[2]/10))), 0)
        self.analog_noise_source_x_0 = analog.noise_source_c(analog.GR_GAUSSIAN, (2/(10**(esno[0]/10))), 0)
        self.Viterbi_Project_vitDec_0_2 = Viterbi_Project.vitDec()
        self.Viterbi_Project_vitDec_0_1_0 = Viterbi_Project.vitDec()
        self.Viterbi_Project_vitDec_0_1 = Viterbi_Project.vitDec()
        self.Viterbi_Project_vitDec_0_0_1 = Viterbi_Project.vitDec()
        self.Viterbi_Project_vitDec_0_0_0_0 = Viterbi_Project.vitDec()
        self.Viterbi_Project_vitDec_0_0_0 = Viterbi_Project.vitDec()
        self.Viterbi_Project_vitDec_0_0 = Viterbi_Project.vitDec()
        self.Viterbi_Project_vitDec_0 = Viterbi_Project.vitDec()
        self.Viterbi_Project_convEnc_0_2 = Viterbi_Project.convEnc()
        self.Viterbi_Project_convEnc_0_1_0 = Viterbi_Project.convEnc()
        self.Viterbi_Project_convEnc_0_1 = Viterbi_Project.convEnc()
        self.Viterbi_Project_convEnc_0_0_1 = Viterbi_Project.convEnc()
        self.Viterbi_Project_convEnc_0_0_0_0 = Viterbi_Project.convEnc()
        self.Viterbi_Project_convEnc_0_0_0 = Viterbi_Project.convEnc()
        self.Viterbi_Project_convEnc_0_0 = Viterbi_Project.convEnc()
        self.Viterbi_Project_convEnc_0 = Viterbi_Project.convEnc()


        ##################################################
        # Connections
        ##################################################
        self.connect((self.Viterbi_Project_convEnc_0, 0), (self.blocks_throttle2_0, 0))
        self.connect((self.Viterbi_Project_convEnc_0_0, 0), (self.blocks_throttle2_0_0, 0))
        self.connect((self.Viterbi_Project_convEnc_0_0_0, 0), (self.blocks_throttle2_0_0_0, 0))
        self.connect((self.Viterbi_Project_convEnc_0_0_0_0, 0), (self.blocks_throttle2_0_0_0_0, 0))
        self.connect((self.Viterbi_Project_convEnc_0_0_1, 0), (self.blocks_throttle2_0_0_1, 0))
        self.connect((self.Viterbi_Project_convEnc_0_1, 0), (self.blocks_throttle2_0_1, 0))
        self.connect((self.Viterbi_Project_convEnc_0_1_0, 0), (self.blocks_throttle2_0_1_0, 0))
        self.connect((self.Viterbi_Project_convEnc_0_2, 0), (self.blocks_throttle2_0_2, 0))
        self.connect((self.Viterbi_Project_vitDec_0, 0), (self.qtgui_bercurve_sink_0, 1))
        self.connect((self.Viterbi_Project_vitDec_0_0, 0), (self.qtgui_bercurve_sink_0, 5))
        self.connect((self.Viterbi_Project_vitDec_0_0_0, 0), (self.qtgui_bercurve_sink_0, 13))
        self.connect((self.Viterbi_Project_vitDec_0_0_0_0, 0), (self.qtgui_bercurve_sink_0, 15))
        self.connect((self.Viterbi_Project_vitDec_0_0_1, 0), (self.qtgui_bercurve_sink_0, 7))
        self.connect((self.Viterbi_Project_vitDec_0_1, 0), (self.qtgui_bercurve_sink_0, 9))
        self.connect((self.Viterbi_Project_vitDec_0_1_0, 0), (self.qtgui_bercurve_sink_0, 11))
        self.connect((self.Viterbi_Project_vitDec_0_2, 0), (self.qtgui_bercurve_sink_0, 3))
        self.connect((self.analog_noise_source_x_0, 0), (self.blocks_add_xx_0, 1))
        self.connect((self.analog_noise_source_x_0_0, 0), (self.blocks_add_xx_0_0, 1))
        self.connect((self.analog_noise_source_x_0_0_0, 0), (self.blocks_add_xx_0_0_0, 1))
        self.connect((self.analog_noise_source_x_0_0_0_0, 0), (self.blocks_add_xx_0_0_0_0, 1))
        self.connect((self.analog_noise_source_x_0_0_1, 0), (self.blocks_add_xx_0_0_1, 1))
        self.connect((self.analog_noise_source_x_0_1, 0), (self.blocks_add_xx_0_1, 1))
        self.connect((self.analog_noise_source_x_0_1_0, 0), (self.blocks_add_xx_0_1_0, 1))
        self.connect((self.analog_noise_source_x_0_2, 0), (self.blocks_add_xx_0_2, 1))
        self.connect((self.analog_random_source_x_0, 0), (self.Viterbi_Project_convEnc_0, 0))
        self.connect((self.analog_random_source_x_0, 0), (self.Viterbi_Project_convEnc_0_0, 0))
        self.connect((self.analog_random_source_x_0, 0), (self.Viterbi_Project_convEnc_0_0_0, 0))
        self.connect((self.analog_random_source_x_0, 0), (self.Viterbi_Project_convEnc_0_0_0_0, 0))
        self.connect((self.analog_random_source_x_0, 0), (self.Viterbi_Project_convEnc_0_0_1, 0))
        self.connect((self.analog_random_source_x_0, 0), (self.Viterbi_Project_convEnc_0_1, 0))
        self.connect((self.analog_random_source_x_0, 0), (self.Viterbi_Project_convEnc_0_1_0, 0))
        self.connect((self.analog_random_source_x_0, 0), (self.Viterbi_Project_convEnc_0_2, 0))
        self.connect((self.analog_random_source_x_0, 0), (self.blocks_delay_0, 0))
        self.connect((self.blocks_add_xx_0, 0), (self.Viterbi_Project_vitDec_0, 0))
        self.connect((self.blocks_add_xx_0_0, 0), (self.Viterbi_Project_vitDec_0_0, 0))
        self.connect((self.blocks_add_xx_0_0_0, 0), (self.Viterbi_Project_vitDec_0_0_0, 0))
        self.connect((self.blocks_add_xx_0_0_0_0, 0), (self.Viterbi_Project_vitDec_0_0_0_0, 0))
        self.connect((self.blocks_add_xx_0_0_1, 0), (self.Viterbi_Project_vitDec_0_0_1, 0))
        self.connect((self.blocks_add_xx_0_1, 0), (self.Viterbi_Project_vitDec_0_1, 0))
        self.connect((self.blocks_add_xx_0_1_0, 0), (self.Viterbi_Project_vitDec_0_1_0, 0))
        self.connect((self.blocks_add_xx_0_2, 0), (self.Viterbi_Project_vitDec_0_2, 0))
        self.connect((self.blocks_delay_0, 0), (self.qtgui_bercurve_sink_0, 8))
        self.connect((self.blocks_delay_0, 0), (self.qtgui_bercurve_sink_0, 12))
        self.connect((self.blocks_delay_0, 0), (self.qtgui_bercurve_sink_0, 0))
        self.connect((self.blocks_delay_0, 0), (self.qtgui_bercurve_sink_0, 6))
        self.connect((self.blocks_delay_0, 0), (self.qtgui_bercurve_sink_0, 10))
        self.connect((self.blocks_delay_0, 0), (self.qtgui_bercurve_sink_0, 14))
        self.connect((self.blocks_delay_0, 0), (self.qtgui_bercurve_sink_0, 2))
        self.connect((self.blocks_delay_0, 0), (self.qtgui_bercurve_sink_0, 4))
        self.connect((self.blocks_throttle2_0, 0), (self.blocks_add_xx_0, 0))
        self.connect((self.blocks_throttle2_0_0, 0), (self.blocks_add_xx_0_0, 0))
        self.connect((self.blocks_throttle2_0_0_0, 0), (self.blocks_add_xx_0_0_0, 0))
        self.connect((self.blocks_throttle2_0_0_0_0, 0), (self.blocks_add_xx_0_0_0_0, 0))
        self.connect((self.blocks_throttle2_0_0_1, 0), (self.blocks_add_xx_0_0_1, 0))
        self.connect((self.blocks_throttle2_0_1, 0), (self.blocks_add_xx_0_1, 0))
        self.connect((self.blocks_throttle2_0_1_0, 0), (self.blocks_add_xx_0_1_0, 0))
        self.connect((self.blocks_throttle2_0_2, 0), (self.blocks_add_xx_0_2, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("gnuradio/flowgraphs", "BER_Test")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.blocks_throttle2_0.set_sample_rate(self.samp_rate)
        self.blocks_throttle2_0_0.set_sample_rate(self.samp_rate)
        self.blocks_throttle2_0_0_0.set_sample_rate(self.samp_rate)
        self.blocks_throttle2_0_0_0_0.set_sample_rate(self.samp_rate)
        self.blocks_throttle2_0_0_1.set_sample_rate(self.samp_rate)
        self.blocks_throttle2_0_1.set_sample_rate(self.samp_rate)
        self.blocks_throttle2_0_1_0.set_sample_rate(self.samp_rate)
        self.blocks_throttle2_0_2.set_sample_rate(self.samp_rate)

    def get_num_curves(self):
        return self.num_curves

    def set_num_curves(self, num_curves):
        self.num_curves = num_curves

    def get_esno(self):
        return self.esno

    def set_esno(self, esno):
        self.esno = esno
        self.analog_noise_source_x_0.set_amplitude((2/(10**(self.esno[0]/10))))
        self.analog_noise_source_x_0_0.set_amplitude((2/(10**(self.esno[2]/10))))
        self.analog_noise_source_x_0_0_0.set_amplitude((2/(10**(self.esno[6]/10))))
        self.analog_noise_source_x_0_0_0_0.set_amplitude((2/(10**(self.esno[7]/10))))
        self.analog_noise_source_x_0_0_1.set_amplitude((2/(10**(self.esno[3]/10))))
        self.analog_noise_source_x_0_1.set_amplitude((2/(10**(self.esno[4]/10))))
        self.analog_noise_source_x_0_1_0.set_amplitude((2/(10**(self.esno[5]/10))))
        self.analog_noise_source_x_0_2.set_amplitude((2/(10**(self.esno[1]/10))))




def main(top_block_cls=BER_Test, options=None):

    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start(1000)
    tb.flowgraph_started.set()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
