import sys
from body import body
from AboutWindow import AboutWindow
from GraphWindow import GraphWindow
from PySide6.QtCore import Qt , QTimer
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QSizePolicy,
    QSlider,
    QVBoxLayout,
    QWidget,
)


class HeatTransferWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Heat Transfor Simulition")
        self.setMinimumSize(940, 720)

        
        self.dt = 0.01
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.current_time = 0.0    #שמירת נתוני התחלה בערך הזמן וערך הטמפ' של כל גוף. 
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []
        

        page = QWidget()
        page.setObjectName("page")
        self.setCentralWidget(page)
        layout = QVBoxLayout(page)
        layout.setContentsMargins(34, 26, 34, 24)
        layout.setSpacing(14)

        eyebrow = QLabel("THERMAL SYSTEMS  /  LAB")
        eyebrow.setObjectName("eyebrow")
        title = QLabel("Heat Transfor Simulition")
        title.setObjectName("title")
        subtitle = QLabel("Two-body heat transfer workspace")
        subtitle.setObjectName("subtitle")
        layout.addWidget(eyebrow)
        layout.addWidget(title)
        layout.addWidget(subtitle)

        panel = QFrame()
        panel.setObjectName("panel")
        grid = QGridLayout(panel)
        grid.setContentsMargins(22, 20, 22, 20)
        grid.setHorizontalSpacing(0)
        grid.setVerticalSpacing(12)
        grid.setColumnStretch(1, 1)
        grid.setColumnStretch(3, 1)

        grid.addWidget(self._make_slider("left"), 0, 0, 3, 1)
        grid.addWidget(self._make_tank("TANK 01", "#d93636"), 0, 1)
        grid.addWidget(self._make_connection(), 0, 2)
        grid.addWidget(self._make_tank("TANK 02", "#111111"), 0, 3)
        grid.addWidget(self._make_slider("right"), 0, 4, 3, 1)

        self.left_slider = panel.findChild(QSlider, "leftHeatSlider")
        self.left_slider.setValue(200)
        self.right_slider = panel.findChild(QSlider, "rightHeatSlider")
        self.right_slider.setValue(0)

        tanks = panel.findChildren(QFrame, "tankGraphic")
        self.tank1 = tanks[1]
        self.tank2 = tanks[0]
        
        
        mass=10
        H_cap=0.15

        self.body1 = body(mass,H_cap,0)   # mass,H_cap,Temp
        self.body2 = body(mass,H_cap,0)   # mass,H_cap,Temp



        
        
        self.left_slider.valueChanged.connect(self.update_tank2_color)
        self.right_slider.valueChanged.connect(self.update_tank1_color)


        grid.addWidget(self._make_temperature(), 1, 1)
        grid.addWidget(self._make_temperature(), 1, 3)
        grid.addWidget(self._make_fields(), 2, 1)
        grid.addWidget(self._make_buttons(), 2, 2)
        grid.addWidget(self._make_fields(), 2, 3)
        layout.addWidget(panel, 1)

        self.inputs = panel.findChildren(QLineEdit)
        temp = panel.findChildren(QLabel, "temperature")
        self.temp1_label = temp[1]
        self.temp2_label = temp[0]


        about_layout = QHBoxLayout()
        about_layout.addStretch()
        self.About = QPushButton("About Me")
        self.About.clicked.connect(self.open_about)
        about_layout.addWidget(self.About)
        about_layout.addStretch()
        layout.addLayout(about_layout)

        self.graph_window: GraphWindow | None = None

    


        self.setStyleSheet(
            """
            QWidget#page {
                background: #0c1522;
                color: #e7f0f7;
                font-family: "Segoe UI";
            }
            QLabel#eyebrow { color: #43d6c5; font-size: 11px; }
            QLabel#title { color: #f3f7fb; font-size: 30px; font-weight: 700; }
            QLabel#subtitle { color: #8fa4b8; font-size: 14px; }
            QFrame#panel {
                background: #121f2e;
                border: 1px solid #25384a;
                border-radius: 16px;
            }
            QFrame#tankCard {
                background: #172738;
                border-radius: 12px;
            }
            QLabel#tankName { font-size: 13px; font-weight: 700; }
            QLabel#smallLabel {
                color: #9eb2c4;
                font-size: 10px;
                font-weight: 700;
            }
            QLabel#temperature {
                background: #172738;
                border: 1px solid #2a4053;
                border-radius: 8px;
                color: #43d6c5;
                font-size: 15px;
                padding: 10px;
            }
            QLineEdit {
                background: #0d1926;
                border: 1px solid #30475b;
                border-radius: 7px;
                color: #eef5fa;
                padding: 9px;
            }
            QPushButton {
                background: #1b3446;
                border: 1px solid #31546b;
                border-radius: 8px;
                color: #eaf3f8;
                font-weight: 700;
                padding: 10px 14px;
            }
            QPushButton#startButton { background: #20a497; color: #071918; }
            QSlider::groove:vertical {
                background: #263b4d;
                width: 6px;
                border-radius: 3px;
            }
            QSlider::handle:vertical {
                background: #43d6c5;
                width: 16px;
                height: 16px;
                margin: 0 -5px;
                border-radius: 8px;
            }
            """
        )


  
    
    def update_tank1_color(self, temp: int):
        red=int(temp*255/200)
        self.tank1.setStyleSheet(f"background: rgb({red},0,0); border-radius: 8px")
        self.temp1_label.setText(f"Temperature   {temp:.1f} °C")
    def update_tank2_color(self, temp: int):
        red=int(temp*255/200)
        self.tank2.setStyleSheet(f"background: rgb({red},0,0); border-radius: 8px")
        self.temp2_label.setText(f"Temperature   {temp:.1f} °C")
    
    def open_about(self):
            self.window_about= AboutWindow()
            self.window_about.show()
    
    @staticmethod
    def _make_tank(name: str, color: str) -> QFrame:
        card = QFrame()
        card.setObjectName("tankCard")
        card.setFixedHeight(220)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        name_label = QLabel(name)
        name_label.setObjectName("tankName")
        name_label.setFixedHeight(20)
        tank = QFrame()
        tank.setObjectName("tankGraphic")
        tank.setFixedHeight(160)
        tank.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        tank.setStyleSheet(
            f"background: {color}; border-radius: 8px;"
        )

        layout.addWidget(name_label, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(tank)
        layout.addStretch()
        return card

    @staticmethod
    def _make_slider(side: str) -> QWidget:
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)
        label = QLabel("HEAT")
        label.setObjectName("smallLabel")
        label.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        slider = QSlider(Qt.Orientation.Vertical)
        slider.setObjectName(f"{side}HeatSlider")
        slider.setRange(0, 200)
        slider.setValue(0)
        slider.setMinimumHeight(190)

        layout.addWidget(label)
        layout.addWidget(slider, alignment=Qt.AlignmentFlag.AlignHCenter)
        return panel

    
    @staticmethod
    def _make_connection() -> QWidget:
        panel = QWidget()
        panel.setFixedHeight(220)
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        label = QLabel("CONDUCTIVITY")
        label.setObjectName("smallLabel")
        label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        label.setFixedHeight(16)

        conductivity = QLineEdit()
        conductivity.setObjectName("conductivityInput")
        conductivity.setPlaceholderText("W / m·K")
        conductivity.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        conductivity.setFixedSize(140, 36)

        pipe = QFrame()
        pipe.setObjectName("heatConductionPipe")
        pipe.setMinimumWidth(190)
        pipe.setFixedHeight(18)
        pipe.setStyleSheet("background: #ff784f;")

        layout.addWidget(label)
        layout.addWidget(conductivity, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(60)
        layout.addWidget(pipe)
        layout.addStretch()
        return panel

    @staticmethod
    def _make_temperature() -> QLabel:
        label = QLabel("Temperature   -- °C")
        label.setObjectName("temperature")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        return label
   

    @staticmethod
    def _make_fields() -> QWidget:
        fields = QWidget()
        layout = QVBoxLayout(fields)
        layout.addWidget(QLineEdit(placeholderText="Mass (kg)"))
        layout.addWidget(QLineEdit(placeholderText="Heat capacity (J/kg·K)"))
        return fields

    def open_graph_window(self) -> None:
        if self.graph_window is None:
            self.graph_window = GraphWindow(self)
        self.graph_window.show()
        self.graph_window.raise_()
        self.graph_window.activateWindow()

    def _make_buttons(self) -> QWidget:
        buttons = QWidget()
        layout = QVBoxLayout(buttons)
        start = QPushButton("Start")
        start.setObjectName("startButton")
        start.setCheckable(True)
        start.clicked.connect(self.start_stop_button_method)
        layout.addWidget(start)
        graphs = QPushButton("Graphs")
        graphs.clicked.connect(self.open_graph_window)
        layout.addWidget(graphs)
        return buttons

    def start_stop_button_method(self, checked: bool) -> None:
        if checked:
            defaults = [1.0, 10.0, 0.4, 10.0, 0.4]
            for inp, defaults in zip(self.inputs, defaults):
                val = max(0.01 , min(1000.0 , float(inp.text() or defaults)))
                inp.setText(str(val))
            self.k = float(self.inputs[0].text() or 1.0)
            t1_init = self.left_slider.value()
            t2_init = self.right_slider.value()

            self.body1 = body(self.inputs[1].text() or 10, self.inputs[2].text() or 0.4, self.left_slider.value())
            self.body2 = body(self.inputs[3].text() or 10, self.inputs[4].text() or 0.4, self.right_slider.value())

            self.current_time = 0.0
            self.time_history = [0.0]
            self.body1_temp_history = [float(self.left_slider.value())]
            self.body2_temp_history = [float(self.right_slider.value())]
               
            self.timer.start(int(self.dt * 1000))
        else:
            self.timer.stop()

    def timer_method(self) -> None:
        dq = self.k * (self.body2.Temprature_body - self.body1.Temprature_body) * self.dt
        t1 = self.body1.add_heat(dq)
        t2 = self.body2.add_heat(-dq)

        self.current_time += self.dt
        self.time_history.append(round(self.current_time, 2))
        self.body1_temp_history.append(t1)
        self.body2_temp_history.append(t2)

        self.right_slider.blockSignals(True)
        self.right_slider.setValue(round(t2))
        self.right_slider.blockSignals(False)
        self.update_tank2_color(t1)

        self.left_slider.blockSignals(True)
        self.left_slider.setValue(round(t1))
        self.left_slider.blockSignals(False)
        self.update_tank1_color(t2)

        
        


def main() -> None:
    app = QApplication.instance() or QApplication(sys.argv)
    window = HeatTransferWindow()
    window.show()
    app.exec()


if __name__=="__main__":
    main()
