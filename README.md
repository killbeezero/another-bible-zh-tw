# Another Bible 繁體中文化 patch

1995 年 Game Boy 戰棋 RPG《Another Bible》（アナザ・バイブル）的非官方繁體中文化。目前版本 v1.3。

**這裡只提供 patch，不含遊戲 ROM，請自備日版 ROM，也請勿在 Issues 索取或張貼 ROM。**

## 內容

- 劇情、選單、道具、魔法、結局全部繁體中文化
- GBC 配色版：把原本只有 Super Game Boy 才有的配色帶到 Game Boy Color
- 「重新開始」先播故事捲軸：按住 A／B 加速，START 跳過；主角使用預設名字
- 金手指選單：在地圖或城鎮按 SELECT 開啟，預設全部關閉

## 需要的 ROM

| 項目 | 值 |
|---|---|
| 大小 | 524,288 bytes |
| CRC32 | `4A486435` |
| MD5 | `ff9196caa266ae36d409ce7e53ddc77a` |
| SHA-1 | `6a5d0da889247169135665dc91f153305e1c71b6` |

必須是未修改的日版。套用時會自動檢查，不符就不會產生檔案。

## 使用方法（擇一）

### 1. 網頁 patcher（Windows／macOS／Linux／手機）

1. 到 [Releases](../../releases/latest) 下載 `patcher.html`，用瀏覽器開啟
2. 選擇版本與你的原版 ROM，按「產生中文版 ROM」

免安裝、可離線使用，ROM 不會上傳。手機若無法直接開啟下載的 HTML，請改用電腦。

### 2. 命令列（Python 3.6 以上）

下載整個專案或 Release 裡的 zip，解壓縮後執行（Windows 請把 `python3` 換成 `py`）：

    python3 patch.py "原版ROM.gb"

會在原版 ROM 旁邊產生兩個版本；後面加 `gbc` 或 `gb` 可只產生其中一個。不會改動原版 ROM，也不會覆寫既有檔案。

### 3. 其他 BPS 工具

`patches/` 裡是標準 BPS 格式，可用 Flips、Rom Patcher JS 等工具套用。

| Patch | 輸出 | 輸出 SHA-1 |
|---|---|---|
| `AnotherBible-zhTW-GBC-v1.3.bps` | GBC 配色版（推薦） | `a8ca1e2292a76abe54e83a35bd97c74b414c177a` |
| `AnotherBible-zhTW-GB-v1.3.bps` | 一般版 | `039ce15d38e509a8f3a9498fdb1266be05722e9c` |

## 測試情況

在 SameBoy 上測過所有地圖、城鎮對話與劇情事件。部分商店對話未逐句確認，其他模擬器與實機未完整測試，問題歡迎開 Issue 回報。

## 授權

- 非官方的個人愛好作品，與 Atlus 無關。遊戲與相關權利歸原權利人所有
- 中文字型：[Fusion Pixel Font](https://github.com/TakWolf/fusion-pixel-font)，SIL OFL 1.1，見 `FONT-LICENSE-OFL.txt`

## English

Unofficial Traditional Chinese translation patch for *Another Bible* (Game Boy, Japan). No ROM is included. Open `patcher.html` in a browser, or run `python3 patch.py rom.gb`, with your own unmodified Japanese ROM (CRC32 `4A486435`).
