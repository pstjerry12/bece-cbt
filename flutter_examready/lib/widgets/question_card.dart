import 'package:material_ui/material_ui.dart';
import 'package:examready_junior_waec/models/question_model.dart';
import 'package:examready_junior_waec/store/store.dart';

class _DiffColor {
  static Color colorFor(String d) {
    switch (d.toLowerCase()) {
      case 'easy':
        return const Color(0xFF0D9488);
      case 'medium':
        return const Color(0xFFf5a623);
      case 'hard':
        return const Color(0xFFe4572e);
      default:
        return Colors.grey;
    }
  }
}

/// A single MCQ question card. Mirrors React QuestionCard.jsx:
/// difficulty chip + topic, question text, 4 option buttons,
/// and (after answering) an explanation block with "✓ Correct." /
/// "✗ Not quite. Answer is X." plus the explanation and 👍/👎 satisfaction.
class QuestionCard extends StatefulWidget {
  final Question q;
  final String? subjectSlug; // enables 👍/👎 satisfaction
  final bool showExplanation; // true in learn/drill; false during mock
  final bool locked; // options unclickable (mock review)
  final int? chosen; // controlled chosen option index
  final ValueChanged<int>? onAnswer;

  const QuestionCard({
    super.key,
    required this.q,
    this.subjectSlug,
    this.showExplanation = true,
    this.locked = false,
    this.chosen,
    this.onAnswer,
  });

  @override
  State<QuestionCard> createState() => _QuestionCardState();
}

class _QuestionCardState extends State<QuestionCard> {
  int? _picked;

  int? get _selected => _picked ?? widget.chosen;

  int get _correctIdx => widget.q.correctIndex;

  void _pick(int i) {
    if (widget.locked || _selected != null) return;
    setState(() => _picked = i);
    widget.onAnswer?.call(i);
  }

  @override
  Widget build(BuildContext context) {
    final q = widget.q;
    final sel = _selected;
    final answered = sel != null;
    final letters = ['A', 'B', 'C', 'D'];

    return Container(
      decoration: BoxDecoration(
        color: Theme.of(context).colorScheme.surface,
        borderRadius: BorderRadius.circular(14),
        border: Border.all(
          color: !answered ? Colors.transparent : sel == _correctIdx ? const Color(0xFF14B8A6) : const Color(0xFFe4572e),
        ),
        boxShadow: const [
          BoxShadow(color: Colors.black12, blurRadius: 6, offset: Offset(0, 2)),
        ],
      ),
      padding: const EdgeInsets.all(16),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          // Difficulty chip + topic
          Row(
            children: [
              Container(
                padding:
                    const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                decoration: BoxDecoration(
                  color: _DiffColor.colorFor(q.difficulty).withValues(alpha: 0.15),
                  borderRadius: BorderRadius.circular(10),
                ),
                child: Text(q.difficulty,
                    style: TextStyle(
                        color: _DiffColor.colorFor(q.difficulty),
                        fontSize: 12,
                        fontWeight: FontWeight.w600)),
              ),
              const SizedBox(width: 8),
              Text(q.topic,
                  style: const TextStyle(fontSize: 12, color: Colors.grey)),
            ],
          ),
          const SizedBox(height: 10),
          Text(q.q, style: const TextStyle(fontSize: 17, height: 1.45)),
          const SizedBox(height: 12),
          // Options
          ...List.generate(q.options.length, (i) {
            final isCorrect = i == _correctIdx;
            final isPicked = i == sel;
            Color? bg;
            Color? fg;
            TextDecoration? deco;
            if (answered) {
              if (isCorrect) {
                bg = const Color(0xFF14B8A6);
                fg = Colors.white;
              } else if (isPicked) {
                bg = const Color(0xFFe4572e);
                fg = Colors.white;
                deco = TextDecoration.lineThrough;
              } else {
                fg = Colors.grey;
              }
            }
            return Padding(
              padding: const EdgeInsets.only(bottom: 8),
              child: Material(
                color: bg ?? Colors.transparent,
                borderRadius: BorderRadius.circular(10),
                child: InkWell(
                  borderRadius: BorderRadius.circular(10),
                  onTap: widget.locked || answered ? null : () => _pick(i),
                  child: Container(
                    padding:
                        const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
                    decoration: BoxDecoration(
                      border: Border.all(
                          color: bg ??
                              Theme.of(context)
                                  .dividerColor
                                  .withValues(alpha: 0.5)),
                      borderRadius: BorderRadius.circular(10),
                    ),
                    child: Row(
                      children: [
                        Text(letters[i],
                            style: TextStyle(
                                fontWeight: FontWeight.bold,
                                color: fg ?? Colors.black87)),
                        const SizedBox(width: 10),
                        Expanded(
                          child: Text(q.options[i],
                              style: TextStyle(
                                  color: fg ?? Colors.black87,
                                  decoration: deco)),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
            );
          }),
          // Explanation after answering
          if (answered && widget.showExplanation) ...[
            const SizedBox(height: 4),
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(14),
              decoration: BoxDecoration(
                color: (sel == _correctIdx
                        ? const Color(0xFF14B8A6)
                        : const Color(0xFFe4572e))
                    .withValues(alpha: 0.08),
                borderRadius: BorderRadius.circular(10),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    sel == _correctIdx
                        ? '✓ Correct.'
                        : '✗ Not quite. Answer is ${letters[_correctIdx]}.',
                    style: TextStyle(
                        fontWeight: FontWeight.w700,
                        fontSize: 14,
                        color: sel == _correctIdx
                            ? const Color(0xFF0D9488)
                            : const Color(0xFFe4572e)),
                  ),
                  if (q.explanation.isNotEmpty) ...[
                    const SizedBox(height: 8),
                    Text(q.explanation,
                        style: const TextStyle(fontSize: 14, height: 1.5)),
                  ],
                  if (widget.subjectSlug != null) ...[
                    const SizedBox(height: 10),
                    Row(
                      children: [
                        Text('Is this question good?',
                            style:
                                TextStyle(fontSize: 13, color: Colors.grey)),
                        const Spacer(),
                        _Thumbs(
                          subject: widget.subjectSlug!,
                          q: q,
                        ),
                      ],
                    ),
                  ],
                ],
              ),
            ),
          ],
        ],
      ),
    );
  }
}

class _Thumbs extends StatefulWidget {
  final String subject;
  final Question q;
  const _Thumbs({required this.subject, required this.q});

  @override
  State<_Thumbs> createState() => _ThumbsState();
}

class _ThumbsState extends State<_Thumbs> {
  @override
  Widget build(BuildContext context) {
    final sat = Store.getSatisfaction(widget.subject, widget.q.id.toString());
    Widget thumb(bool up) {
      final on = sat == (up ? 'up' : 'down');
      return Padding(
        padding: const EdgeInsets.only(left: 6),
        child: Material(
          color: on ? const Color(0xFF0D9488) : Colors.transparent,
          borderRadius: BorderRadius.circular(14),
          child: InkWell(
            borderRadius: BorderRadius.circular(14),
            onTap: () {
              Store.setSatisfaction(widget.subject, widget.q.id.toString(), up);
              setState(() {});
            },
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
              child: Text(up ? '👍' : '👎',
                  style: TextStyle(fontSize: 18, color: on ? Colors.white : Colors.black87)),
            ),
          ),
        ),
      );
    }

    return Row(children: [
      thumb(true),
      thumb(false),
    ]);
  }
}
