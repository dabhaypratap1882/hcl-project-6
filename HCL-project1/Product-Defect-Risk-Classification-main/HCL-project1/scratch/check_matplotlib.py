try:
    import matplotlib
    print('MATPLOTLIB_OK', matplotlib.__version__)
except Exception as e:
    print('MATPLOTLIB_ERROR', repr(e))
