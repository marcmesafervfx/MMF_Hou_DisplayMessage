import sys,os
from PySide6 import QtWidgets, QtCore, QtGui

DIR = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.join(DIR, "icons")

WARNING = os.path.join(ICONS, "warning.png")
FORBIDDEN = os.path.join(ICONS, "forbidden.png")
INFO = os.path.join(ICONS, "info.png")



class exception(QtWidgets.QWidget):
    # A custom QWidget to display messages with optional severity icons and details

    def __init__(self, title_mssg="", text_mssg="", severity=0, parent=None):
        # If no parent is provided, attempt to use Houdini's main window as parent
        if parent is None:
            try:
                import hou
                parent = hou.qt.mainWindow()
            except:
                pass
        
        # Initialize the QWidget with the given parent
        super(exception, self).__init__(parent)
        
        # Get the directory of the current script to locate icon files
        self.WARNING = WARNING
        self.FORBIDDEN = FORBIDDEN
        
        # Choose icon based on severity: 0 = warning, otherwise forbidden
        self.iconSeverity = self.WARNING if severity == 0 else self.FORBIDDEN
        
        # Set window flags to stay on top and allow window features
        self.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint | QtCore.Qt.Window)
        
        # Set window title
        self.setWindowTitle("Exception Message")
        
        # Automatically adjust size based on content
        self.adjustSize()
        
        # Initialize UI components
        self.initUI(title_mssg, text_mssg)
        
        # Connect signals to their respective slots
        self.signals()
     
    
    def initUI(self, title_mssg, text_mssg):
        # Initialize the user interface

        # OK button to close the message window
        self.ok = QtWidgets.QPushButton("OK")
        self.ok.setMaximumSize(75, 23)
        self.ok.setMinimumSize(75, 23)
        
        # Main message label
        self.mssg = QtWidgets.QLabel(title_mssg)
        
        # Checkbox to show/hide detailed message
        self.check = QtWidgets.QCheckBox("Show Details")
        
        # Text box for detailed message
        self.text = QtWidgets.QTextEdit()
        self.text.setText(text_mssg)
        self.text.setReadOnly(True)  # User cannot edit the text
        self.text.setLineWrapMode(QtWidgets.QTextEdit.NoWrap)  # No wrapping for readability
        self.text.setMinimumSize(400, 200)
        self.text.hide()  # Hidden initially
        
        # Icon representing severity
        self.icon = QtWidgets.QLabel()
        pixmap = QtGui.QPixmap(self.iconSeverity).scaled(
            50, 50, QtCore.Qt.KeepAspectRatio, QtCore.Qt.SmoothTransformation
        )
        self.icon.setPixmap(pixmap)
        
        # Horizontal line separator
        self.line = QtWidgets.QFrame()
        self.line.setFrameStyle(QtWidgets.QFrame.Plain | QtWidgets.QFrame.HLine)

        # Detectable spacer
        self.spacer = QtWidgets.QSpacerItem(0, 0, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        
        # Layout for icon (vertical)
        self.iconLayout = QtWidgets.QVBoxLayout()
        self.iconLayout.addWidget(self.icon)
        self.iconLayout.addStretch() 
        
        # Layout for message and checkbox (vertical)
        self.infoLayout = QtWidgets.QVBoxLayout()
        self.infoLayout.addWidget(self.mssg)
        self.infoLayout.addWidget(self.check)
        self.infoLayout.addItem(self.spacer)
        self.infoLayout.addWidget(self.text)
        self.infoLayout.setSpacing(10)
        
        # Combine icon and message layouts horizontally
        self.layoutText = QtWidgets.QHBoxLayout()
        self.layoutText.addLayout(self.iconLayout)
        self.layoutText.addLayout(self.infoLayout)
        self.layoutText.setContentsMargins(10,10,10,0)
        
        # Layout for OK button (horizontal, aligned to right)
        self.layoutButton = QtWidgets.QHBoxLayout()
        self.layoutButton.addStretch()
        self.layoutButton.addWidget(self.ok)
        self.layoutButton.setContentsMargins(10,0,10,10)
        
        # Combine the message and button layouts vertically
        self.layoutLineText = QtWidgets.QVBoxLayout()
        self.layoutLineText.addLayout(self.layoutText)
        self.layoutLineText.addWidget(self.line)
        self.layoutLineText.addLayout(self.layoutButton)
        
        # Set the main layout of the widget
        self.layout = QtWidgets.QHBoxLayout(self)
        self.layout.addLayout(self.layoutLineText)
        self.layout.setSpacing(12)
        self.layout.setContentsMargins(0,0,0,0)
    
    
    def signals(self):
        # Connect UI signals to methods
        
        # Close window on OK
        self.ok.clicked.connect(self.close)

        # Toggle details on checkbox change  
        self.check.stateChanged.connect(self.showDetails) 
    
    
    def showDetails(self):
        # Show or hide the detailed message text box

        if self.check.isChecked():
            self.spacer.changeSize(0, 0, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Minimum)
            self.text.show()

        else:
            self.spacer.changeSize(0, 0, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
            self.text.hide()

        # Re-activate layout and adjust window size
        self.layout.invalidate()
        self.layout.activate()
        self.adjustSize()



class info(QtWidgets.QWidget):
    # A custom QWidget to display messages with optional severity icons and details

    def __init__(self, mssg="", parent=None):
        # If no parent is provided, attempt to use Houdini's main window as parent
        if parent is None:
            try:
                import hou
                parent = hou.qt.mainWindow()
            except:
                pass
        
        # Initialize the QWidget with the given parent
        super(info, self).__init__(parent)
        
        # Get the directory of the current script to locate icon files
        self.INFO = INFO
        
        # Set window flags to stay on top and allow window features
        self.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint | QtCore.Qt.Window)
        
        # Set window title
        self.setWindowTitle("Information Message")
        
        # Automatically adjust size based on content
        self.adjustSize()
        self.setFixedHeight(120)
        
        # Initialize UI components
        self.initUI(mssg)

        # Set signals
        self.signals()
        
    
    def initUI(self, mssg):
        # Initialize the user interface

        # OK button to close the message window
        self.ok = QtWidgets.QPushButton("OK")
        self.ok.setMaximumSize(75, 23)
        self.ok.setMinimumSize(75, 23)
        
        # Main message label
        self.mssg = QtWidgets.QLabel(mssg)
        
        # Icon representing severity
        self.icon = QtWidgets.QLabel()
        pixmap = QtGui.QPixmap(self.INFO).scaled(
            50, 50, QtCore.Qt.KeepAspectRatio, QtCore.Qt.SmoothTransformation
        )
        self.icon.setPixmap(pixmap)
        
        # Horizontal line separator
        self.line = QtWidgets.QFrame()
        self.line.setFrameStyle(QtWidgets.QFrame.Plain | QtWidgets.QFrame.HLine)
        
        # Layout for icon (vertical)
        self.iconLayout = QtWidgets.QVBoxLayout()
        self.iconLayout.addWidget(self.icon)
        self.iconLayout.addStretch() 
        
        # Layout for message and checkbox (vertical)
        self.infoLayout = QtWidgets.QVBoxLayout()
        self.infoLayout.addWidget(self.mssg)
        self.infoLayout.addStretch()
        self.infoLayout.setContentsMargins(0,15,0,0)
        
        # Combine icon and message layouts horizontally
        self.layoutText = QtWidgets.QHBoxLayout()
        self.layoutText.addLayout(self.iconLayout)
        self.layoutText.addLayout(self.infoLayout)
        self.layoutText.addStretch()
        self.layoutText.setContentsMargins(10,10,10,0)
        
        # Layout for OK button (horizontal, aligned to right)
        self.layoutButton = QtWidgets.QHBoxLayout()
        self.layoutButton.addStretch()
        self.layoutButton.addWidget(self.ok)
        self.layoutButton.setContentsMargins(10,0,10,10)
        
        # Combine the message and button layouts vertically
        self.layoutLineText = QtWidgets.QVBoxLayout()
        self.layoutLineText.addLayout(self.layoutText)
        self.layoutLineText.addStretch()
        self.layoutLineText.addWidget(self.line)
        self.layoutLineText.addLayout(self.layoutButton)
        
        # Set the main layout of the widget
        self.layout = QtWidgets.QHBoxLayout(self)
        self.layout.addLayout(self.layoutLineText)
        self.layout.setSpacing(12)
        self.layout.setContentsMargins(0,0,0,0)

    
    def signals(self):
        # Connect UI signals to methods

        # Close window on OK
        self.ok.clicked.connect(self.close)  



def get_qt_app():
    # Create Qt App if it doesn't exist

    app = QtWidgets.QApplication.instance()
    if app is None:
        app = QtWidgets.QApplication(sys.argv)
    return app


def show_exception(title, text, severity=0):
    # Show UI Exception

    app = get_qt_app()
    w = exception(title, text, severity)
    w.show()
    app.exec()


def show_info(title):
    # Show UI Info

    app = get_qt_app()
    w = info(title)
    w.show()
    app.exec()



# Use it in the current file
if __name__ == "__main__":
    app = get_qt_app()
    
    show_exception(
        "Quick Title",
        "Forbidden Message",
        1

    )
    show_exception(
        "Quick Title",
        "Warning Message",
        0

    )
    show_info("The script ran properly.")