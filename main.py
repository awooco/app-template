import webview

webview.create_window('app-template', 'src/index.html')
webview.start(ssl=True)