
# 自动记账APP（Android）

## 功能
- 本地SQLite记账
- 添加账单
- 查看账单
- KivyMD安卓界面
- 可扩展OCR识别

## 打包APK步骤

### Linux / WSL
```bash
pip install buildozer
buildozer android debug
```

APK 输出目录：
```bash
bin/
```

## 后续可扩展
- PaddleOCR截图识别
- 图表统计
- CSV导入导出
- 分类分析
