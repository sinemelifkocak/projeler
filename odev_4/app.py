import sys
import requests
import numpy as np
from PyQt5.QtWidgets import *
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure

class PlotCanvas(FigureCanvasQTAgg):
    def __init__(self):
        self.fig = Figure()
        self.ax = self.fig.add_subplot(111, projection="3d")
        super().__init__(self.fig)

    def draw_route(self, points):
        self.ax.clear()

        lat = np.array([p["lat"] for p in points])
        lon = np.array([p["lon"] for p in points])
        alt = np.array([p["alt"] for p in points])

        self.ax.plot3D(lon, lat, alt, linewidth=2)
        self.ax.set_xlabel("Longitude")
        self.ax.set_ylabel("Latitude")
        self.ax.set_zlabel("Altitude")
        self.draw()

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Uçuş Verisi Görüntüleyici")

        layout = QVBoxLayout()

        self.input_id = QLineEdit()
        self.input_id.setPlaceholderText("Uçuş ID gir...")

        self.button = QPushButton("Sorgula")
        self.button.clicked.connect(self.query_flight)

        self.info_label = QLabel("Bilgi burada görünecek.")

        self.canvas = PlotCanvas()

        layout.addWidget(self.input_id)
        layout.addWidget(self.button)
        layout.addWidget(self.info_label)
        layout.addWidget(self.canvas)

        self.setLayout(layout)

    def query_flight(self):
        try:
            flight_id = int(self.input_id.text())
        except:
            self.info_label.setText("Lütfen geçerli bir ID girin!")
            return

        response = requests.post(
            "http://127.0.0.1:5000/get_flight",
            json={"id": flight_id}
        ).json()

        if response["status"] == "NOT_FOUND":
            self.info_label.setText("Uçuş bulunamadı!")
            return

        points = response["points"]

        self.canvas.draw_route(points)

        first = points[0]
        last = points[-1]

        self.info_label.setText(
            f"Nokta Sayısı: {len(points)}\n"
            f"İlk Konum: {first}\n"
            f"Son Konum: {last}"
        )

app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec_())
