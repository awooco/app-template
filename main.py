import os
import sys
import webview


def resource_path(relative_path):
  if hasattr(sys, '_MEIPASS'):
    return os.path.join(sys._MEIPASS, relative_path)
  return os.path.join(os.path.abspath('.'), relative_path)


html_path = resource_path('src/index.html')
webview.create_window('app-template', html_path)
webview.start()
