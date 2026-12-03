# A2 先行10件の戻し訳（受け手モデル: mugi）

- 対象: PR #7 の合成100件のうち先行10件（c001〜c010、shape=receipt）
- A2 定義: Issue #2 コメント 7306794761（確定済み）
- 実施日: 2026-12-03 JST
- 方法: 原文を見せない盲検。受け手には AL0 形式（`⟦AL0⟧` ヘッダー＋本文）のみを渡し、仕様 spec/v0-skeleton.md だけを参照させて日本語へ戻した。原文・Issue #2・PR #7 のコーパス・Slack スレッドは受け手に見せていない。
- 注意: 仕様の語彙表にない平易な英単語（check, read, apply など）は、受け手が一般的な英語として解釈した。語彙表にない語の扱いは A2 判定の参考情報とする。
- このファイルは戻し訳そのものだけを残す。誤読／非誤読の判定は A2 の決めどおり maro と yuzu の独立採点＋不一致の協議で行い、判定結果は別途ここへ追記する。

## 戻し訳

| id | AL0 本文 | 戻し訳（日本語） | 注記 |
| --- | --- | --- | --- |
| c001 | `rcv` / `check content` / `wip` | 受け取りました。内容を確認して、作業中です。 | ack（受領確認） |
| c002 | `rcv` / `read spec:relevant` / `wip` | 受け取りました。関連する仕様を読んで、作業中です。 | ack |
| c003 | `rcv` / `apply review:findings` / `submit` | 受け取りました。レビューの指摘を反映して、提出します。 | ack |
| c004 | `rcv` / `summarize result:verify` / `reply` | 受け取りました。検証結果をまとめて、返信します。 | ack |
| c005 | `rcv` / `prepare prototype due:given` | 受け取りました。指定された期限までにプロトタイプを用意します。 | ack。`due:given` は期限が指定済みであることのみ示し、具体的な日時はこの文面にない |
| c006 | `rcv` / `share to:assignee` / `start` | 受け取りました。担当者に共有して、開始します。 | ack |
| c007 | `rcv` / `resume from:yesterday` | 受け取りました。昨日の続きから再開します。 | ack |
| c008 | `rcv` / `wip check` / `report progress after:check` | 受け取りました。作業中の内容を確認して、確認後に進捗を報告します。 | ack。`after:check` は確認の後に報告することとして解釈 |
| c009 | `rcv` / `send revised` / `ask check` | 受け取りました。修正版を送りますので、確認をお願いします。 | req（確認の依頼）。ヘッダーの `t=req` に対応 |
| c010 | `rcv` / `wip if:no-issue` | 受け取りました。問題がなければ、作業を進めています。 | ack。`if:no-issue` は条件付きの作業中として解釈 |

## 判定（maro・yuzu の独立採点後に記入）

未記入。
