import 'package:material_ui/material_ui.dart';
import 'package:examready_junior_waec/models/question_model.dart';
import 'package:examready_junior_waec/theme.dart';
import 'package:examready_junior_waec/widgets/common.dart';
import 'package:examready_junior_waec/widgets/question_view.dart';

class ReviewItem {
  final String subject;
  final Question question;
  final int? chosen;
  const ReviewItem(this.subject, this.question, this.chosen);
}

/// Steps through questions showing the right answer and why.
class ReviewScreen extends StatefulWidget {
  final String title;
  final List<ReviewItem> items;
  const ReviewScreen({super.key, required this.title, required this.items});

  @override
  State<ReviewScreen> createState() => _ReviewScreenState();
}

class _ReviewScreenState extends State<ReviewScreen> {
  int _idx = 0;

  @override
  Widget build(BuildContext context) {
    final item = widget.items[_idx];
    final last = _idx == widget.items.length - 1;
    return AppPage(
      title: widget.title,
      footer: Row(
        children: [
          Expanded(
            child: AppButton('Previous',
                outlined: true, onTap: _idx == 0 ? null : () => setState(() => _idx--)),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: AppButton(last ? 'Done' : 'Next',
                onTap: last ? () => Navigator.pop(context) : () => setState(() => _idx++)),
          ),
        ],
      ),
      children: [
        Text('${_idx + 1} of ${widget.items.length} · ${item.subject}',
            style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w700, color: C.muted)),
        const SizedBox(height: 12),
        QuestionView(q: item.question, chosen: item.chosen, reveal: true),
      ],
    );
  }
}
