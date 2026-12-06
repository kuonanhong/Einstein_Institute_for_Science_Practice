# 小郭論文影音導讀

[影片總覽](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/videos)可依機構、論文或主題搜尋。第十輯每篇一部，按章節按鈕可跳至推導、數值核對或自測。每張卡附影片、繁中逐字稿、字幕、研究限制和論文來源。影片為中文合成旁白搭配逐頁講解，沒有使用原作者的聲音或影像。

## 閱讀數式

先看畫面的符號和成立條件，再聽推理。口述會把部分符號改為文字，部分外文縮寫、負號和單位的合成讀音可能不準。精確數值以畫面、導讀及原論文為準。字幕已嵌入畫面，另提供可搜尋的 WebVTT。語音與字幕依短句對齊，沒有逐字標時。每篇的核算範圍沿用研究檔案。

## 製作與檢查

開場問題在 data/lecture-prompts.txt，依第十輯編號排列。五份分區 JSON 的逐步講解依各篇推導順序排列。其他段落取自研究檔案。製作程式讀取已建置的 exports/frontier-dossiers.json。網站正常建置直接使用已完成檔案，不必安裝語音模型。

本機製作使用 macOS CoreText、Python 3.11、FFmpeg、Pillow、NumPy、cn2an、opencc-python-reimplemented 及 sherpa-onnx。語音使用 [sherpa-onnx 中文模型](https://k2-fsa.github.io/sherpa/onnx/tts/pretrained_models/vits.html) 的 vits-icefall-zh-aishell3，說話者編號 3。訓練語料為 [AISHELL-3](https://www.openslr.org/93/)，由北京希爾貝殼科技提供，語料授權為 Apache 2.0。此版模型原生語音為 8 kHz 單聲道。影片以 H.264 和 AAC 編碼，字幕切換時更新畫面，保留講解與停頓時間。

[下載模型壓縮檔](https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-icefall-zh-aishell3.tar.bz2)後核對 SHA-256 為 ab468db3a3308cdd861495e0db2f25d79418a0c00639f74944c7cdf5dd8c6ec1，再解壓縮。下列示例將語音快取與中間圖檔留在網站外。若更換模型、說話者或速度，另用新的工作目錄。重新合成時長可能不同，應一併更新章節與字幕。

```sh
python3 scripts/make_lectures.py /path/to/vits-icefall-zh-aishell3 /path/to/work --jobs 3
python3 scripts/verify_lectures.py
npm run check
npm test
npm run build
```

檢查程式逐片解碼，核對音視訊長度、每一段字幕與畫面切換時間、各章起點及各段是否有音訊。這些自動檢查無法代替逐句聽校。
