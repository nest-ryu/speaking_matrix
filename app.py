# -*- coding: utf-8 -*-
"""Streamlit 진입점(app.py).

실제 앱은 같은 폴더의 ``speaking_matrix.py`` 이며, 이 파일은 저장소 루트에
``app.py`` 하나만 지정해도 그대로 실행되도록 연결만 한다. (원본 파일은 그대로 유지)

- 원본 앱은 ``from config import ...`` 로 같은 폴더의 config.py 를 불러오므로
  저장소 루트를 import 경로에 추가한다.
- Streamlit 은 화면을 갱신할 때마다 이 파일을 다시 실행하기 때문에
  ``import`` 대신 ``runpy.run_path`` 로 원본 스크립트를 매번 새로 실행한다.
  (import 는 첫 실행 뒤 캐시되어 다시 실행되지 않는다.)
"""

import os
import runpy
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

runpy.run_path(os.path.join(BASE_DIR, "speaking_matrix.py"), run_name="__main__")
