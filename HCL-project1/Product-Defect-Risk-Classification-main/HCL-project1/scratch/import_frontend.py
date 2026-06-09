try:
    import importlib
    importlib.import_module('frontend.app')
    print('IMPORT_OK')
except Exception as e:
    import traceback
    traceback.print_exc()
