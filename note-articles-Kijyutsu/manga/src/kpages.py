"""過去問 記述式の学習まんが：台本で使う定番のページ（式の板・図＋式の板・つまずき・扉・まとめ）。
make(ID) で、図の名前の頭に ID を付ける関数をそろえて返す（どの編でも同じ形のページになる）。"""
from types import SimpleNamespace
from manga_kata import S, T
from koma import page, fig_b, board_b, talk_b, scene_b, row_b


def make(ID):
    def n(name):
        return f'{ID}_{name}'

    def board_page(caption, aim, name, rows, talk, narration=None, art='The student and the teacher talk at a whiteboard.'):
        """式の板1枚＋会話の帯"""
        return page(caption, aim, [board_b(n(name), rows, narration), talk_b(talk, art)])

    def fig_board_page(caption, aim, fig, fig_narr, name, rows, talk, narration=None, art='The student points up at the figure; the teacher nods.'):
        """正確な図＋式の板＋会話の帯"""
        return page(caption, aim, [fig_b(fig, fig_narr), board_b(n(name), rows, narration), talk_b(talk, art)])

    def stop_page(caption, s_line, name, rows, t_ask, s_reply):
        """つまずき：生徒の誤答と先生のストップ（上の2コマ）→ 式の板（誤りと正しい読み）→ 会話"""
        return page(f'つまずき：{caption}', '生徒が誤答し、先生が止める。読者も一緒に立ち止まる。', [
            row_b([scene_b('The student points at the question card confidently.', 'student only', [(S, s_line)]),
                   scene_b('The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.', 'teacher only', [(T, '待ちなさい！')])], h=270),
            board_b(n(name), rows),
            talk_b([(T, t_ask), (S, s_reply)], 'The teacher points at the board; the student sweats and leans back in surprise.')])

    def title_page(title, question, s_line, t_line):
        return page('扉：' + title, '問いを1枚の絵で見せ、生徒が自信満々で罠に向かう姿で興味を引く。', [
            scene_b('Title page. The student sits at a study desk holding a big question card, smiling confidently. The bird teacher peeks in '
                    'from the right edge with narrowed eyes. Large title lettering at the top in dark navy with the key word on a yellow '
                    'highlighter band; the question is written on the card.', 'student at center-left (large), teacher peeking from the right edge',
                    words=[title, question]),
            talk_b([(S, s_line), (T, t_line)], 'The student gives a confident thumbs-up; the teacher crosses his wings, unimpressed.')])

    def summary_page(name, head, rows, s_end, t_end):
        return page(f'まとめ：{head}', '結論・覚え方を1ページにまとめ、生徒が自分の言葉で言い直す。', [
            board_b(n(name), [('head', head)] + rows),
            talk_b([(S, s_end), (T, t_end)], 'The student, relieved and determined, holds her pencil up; the teacher smiles warmly with wings on hips.')])

    return SimpleNamespace(n=n, board_page=board_page, fig_board_page=fig_board_page, stop_page=stop_page,
                           title_page=title_page, summary_page=summary_page)
