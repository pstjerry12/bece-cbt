import 'package:material_ui/material_ui.dart';
import 'package:examready_junior_waec/models/question_model.dart';
import 'package:examready_junior_waec/theme.dart';

/// A question and its four options.
///
/// With [reveal] false the chosen option is only highlighted and can be
/// changed. With [reveal] true the answer is locked, marked and explained.
class QuestionView extends StatelessWidget {
  final Question q;
  final int? chosen;
  final bool reveal;
  final ValueChanged<int>? onChoose;
  const QuestionView({super.key, required this.q, this.chosen, this.reveal = false, this.onChoose});

  static const _letters = ['A', 'B', 'C', 'D'];

  @override
  Widget build(BuildContext context) {
    final right = chosen == q.correctIndex;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Text(q.q, style: heading(20, weight: FontWeight.w600)),
        const SizedBox(height: 14),
        for (int i = 0; i < q.options.length; i++) _option(i),
        if (reveal) ...[
          const SizedBox(height: 6),
          Container(
            padding: const EdgeInsets.all(14),
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(12),
              border: Border.all(color: C.line),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  right
                      ? 'Correct. Well done.'
                      : chosen == null
                          ? 'Not answered. The answer is ${_letters[q.correctIndex]}.'
                          : 'Not quite. The answer is ${_letters[q.correctIndex]}.',
                  style: TextStyle(fontWeight: FontWeight.w700, color: right ? C.green : C.red),
                ),
                if (q.explanation.isNotEmpty) ...[
                  const SizedBox(height: 6),
                  Text(q.explanation, style: const TextStyle(fontSize: 15, height: 1.5)),
                ],
              ],
            ),
          ),
        ],
      ],
    );
  }

  Widget _option(int i) {
    final picked = i == chosen;
    var border = picked ? C.navy : C.edge;
    var fill = picked ? C.tint : Colors.white;
    var badge = picked ? C.navy : Colors.white;
    if (reveal && i == q.correctIndex) {
      border = badge = C.green;
      fill = C.greenBg;
    } else if (reveal && picked) {
      border = badge = C.red;
      fill = C.redBg;
    }
    return Padding(
      padding: const EdgeInsets.only(bottom: 8),
      child: Material(
        color: fill,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(14),
          side: BorderSide(color: border, width: 2),
        ),
        clipBehavior: Clip.antiAlias,
        child: InkWell(
          onTap: reveal || onChoose == null ? null : () => onChoose!(i),
          child: Container(
            constraints: const BoxConstraints(minHeight: 54),
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
            child: Row(
              children: [
                Container(
                  width: 32,
                  height: 32,
                  alignment: Alignment.center,
                  decoration: BoxDecoration(
                    shape: BoxShape.circle,
                    color: badge,
                    border: Border.all(color: badge == Colors.white ? C.edge : badge, width: 2),
                  ),
                  child: Text(_letters[i],
                      style: TextStyle(
                          fontWeight: FontWeight.w800, color: badge == Colors.white ? C.ink : Colors.white)),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Text(q.options[i],
                      style: TextStyle(fontSize: 17, fontWeight: picked ? FontWeight.w700 : FontWeight.w400)),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
