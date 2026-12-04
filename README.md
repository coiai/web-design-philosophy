# Web Design Philosophy

日本語 | [English](README.en.md)

ディスプレイの時代のための、Webデザインの思想・原則・設計書。

> **紙面は一度に全体が見える。Webは、時間をかけて縦に読み進められる。だから設計するのは画面ではなく、読み進める流れである。**

ただし、サイトのページには役割の違いがある。ブログやIR情報のように読ませるページは本の本文に、トップページやサービスのページは本の表紙やポスターに当たる。役割が違えば正しい設計も違うので、土台を共通にしたまま、文字と構成の設計を分ける（[01 思想](docs/01-philosophy.md#ページの役割で設計を分ける)）。

## 出典

| 領域 | 出典 |
| --- | --- |
| レイアウト | Müller-Brockmann, J. (1981). *Grid Systems in Graphic Design*. Niggli. |
| 色彩 | Itten, J. (1961). *Kunst der Farbe*. Otto Maier.（英訳 *The Art of Color*） |
| 色彩 | Albers, J. (1963). *Interaction of Color*. Yale University Press. |
| 機能 | Norman, D. A. (2013). *The Design of Everyday Things* (Revised and expanded ed.). Basic Books.（邦訳『誰のためのデザイン？ 増補・改訂版』新曜社、2015） |
| 表紙 | Rand, P. (1965). "Design and the Play Instinct". *Education of Vision*.（全文を [paulrand.design](https://paulrand.design/writing/articles/1965-design-and-the-play-instinct.html) で確認） |
| 表紙 | Vignelli, M. (2010). *The Vignelli Canon*. Lars Müller Publishers.（[RIT Vignelli Center の PDF](https://www.rit.edu/vignellicenter/sites/rit.edu.vignellicenter/files/documents/The%20Vignelli%20Canon.pdf) で確認。見開きの PDF のため、ページではなく節の名前で示す） |
| 姿勢 | Rams, D. "Ten principles for good design". [Vitsoe](https://www.vitsoe.com/gb/about/good-design) |

文中では（著者 年）の形で示す。紙の時代の考え方は、固定された紙面を前提にした「答え」ではなく、関係を扱う「考え方」として扱う。Apple HIG のような既存ガイドラインは部品の使い勝手の参考にとどめる。

## 構成

文書は三層で考える。

1. **思想**：なぜそうするのか
2. **原則**：判断の基準
3. **設計書・ガイドライン**：具体的な数値や規則

| 章 | 内容 |
| --- | --- |
| [01 思想](docs/01-philosophy.md) | ディスプレイ時代のデザインとは何か |
| [02 原則](docs/02-principles.md) | レイアウト、文字、色彩、機能 |
| [03 設計の単位](docs/03-units.md) | グリッド、縦のリズム、文字サイズの段階 |
| [04 可変性への対応](docs/04-fluidity.md) | 画面幅、一行の文字数、カラムの変化 |
| [05 スクロールの設計](docs/05-scroll.md) | 節、流れ、現在位置の手がかり |
| [06 色彩の体系](docs/06-color.md) | 役割ごとの色、明暗モード、対比の確認 |
| [07 操作と反応](docs/07-interaction.md) | 部品の見た目、状態、フィードバック |
| [08 判断の基準](docs/08-questions.md) | 迷ったときに原則に立ち返る問い |

具体的な数値と規則は [デザインガイドライン](guidelines/README.md) にまとめ、[`tokens.css`](guidelines/tokens.css) に実装している。規則は、上から順に読まれるページ（読むモード、[見本](guidelines/example.html)）と、見て選ばれるページ（見るモード、[見本](guidelines/example-top.html)）で分けている。規則を守った画面をさらに美しくするための[詰めの手順](guidelines/refinement.md)は、AI のエージェントも同じ手順で進められるように書いてある（[AGENTS.md](AGENTS.md)）。

## ライセンス

[CC BY 4.0](LICENSE)。ただし `guidelines/images/photos/` の写真は、それぞれのライセンスに従う（[CREDITS](guidelines/images/photos/CREDITS.md)）。
