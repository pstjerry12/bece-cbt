import 'dart:math';

import 'package:material_ui/material_ui.dart';
import 'package:examready_junior_waec/data/questions_data.dart';
import 'package:examready_junior_waec/models/question_model.dart';
import 'package:examready_junior_waec/store/store.dart';
import 'package:examready_junior_waec/theme.dart';
import 'package:examready_junior_waec/widgets/common.dart';
import 'package:examready_junior_waec/widgets/question_view.dart';

/// Choose subject, topic and number of questions.
class PracticeSetupScreen extends StatefulWidget {
  final String slug;
  const PracticeSetupScreen({super.key, required this.slug});

  @override
  State<PracticeSetupScreen> createState() => _PracticeSetupScreenState();
}

class _PracticeSetupScreenState extends State<PracticeSetupScreen> {
  static const _all = 'All topics';
  late String _slug = widget.slug;
  String _topic = _all;
  int _count = 20;

  void _start() {
    final bank = QuestionsData.bankFor(_slug)!;
    final pool = List<Question>.from(_topic == _all ? bank.questions : bank.questionsForTopic(_topic))
      ..shuffle(Random());
    Navigator.pushReplacement(
      context,
      MaterialPageRoute(
        builder: (_) => PracticeScreen(slug: _slug, questions: pool.take(_count).toList()),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final bank = QuestionsData.bankFor(_slug)!;
    return AppPage(
      title: 'Practise',
      footer: AppButton('Start practice', onTap: _start),
      children: [
        const Label('1. Choose a subject'),
        Picker<String>(
          value: _slug,
          items: [for (final s in QuestionsData.subjects) s['slug'] as String],
          label: (slug) => QuestionsData.bankFor(slug)!.display,
          onPick: (slug) => setState(() {
            _slug = slug;
            _topic = _all;
          }),
        ),
        const Label('2. Choose a topic'),
        Picker<String>(
          value: _topic,
          items: [_all, for (final t in bank.topics) t['name'] as String],
          label: (t) => t,
          detail: (t) => t == _all ? null : '${bank.questionsForTopic(t).length}',
          onPick: (t) => setState(() => _topic = t),
        ),
        const Label('3. How many questions?'),
        Row(
          children: [
            for (final n in const [10, 20, 30]) ...[
              Expanded(
                child: AppButton('$n',
                    outlined: n != _count, onTap: () => setState(() => _count = n)),
              ),
              if (n != 30) const SizedBox(width: 10),
            ],
          ],
        ),
      ],
    );
  }
}

/// One question at a time, explained as soon as it is answered.
class PracticeScreen extends StatefulWidget {
  final String slug;
  final List<Question> questions;
  const PracticeScreen({super.key, required this.slug, required this.questions});

  @override
  State<PracticeScreen> createState() => _PracticeScreenState();
}

class _PracticeScreenState extends State<PracticeScreen> {
  late final List<int?> _answers = List<int?>.filled(widget.questions.length, null);
  int _idx = 0;

  void _choose(int i) {
    final q = widget.questions[_idx];
    setState(() => _answers[_idx] = i);
    Store.recordAnswer(widget.slug, q.id.toString(), q.topic, i == q.correctIndex);
  }

  @override
  Widget build(BuildContext context) {
    final q = widget.questions[_idx];
    final last = _idx == widget.questions.length - 1;
    final score = [
      for (int i = 0; i < _answers.length; i++)
        if (_answers[i] == widget.questions[i].correctIndex) i
    ].length;
    return AppPage(
      title: QuestionsData.bankFor(widget.slug)!.display,
      footer: Row(
        children: [
          Expanded(
            child: AppButton('Previous',
                outlined: true, onTap: _idx == 0 ? null : () => setState(() => _idx--)),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: AppButton(last ? 'Finish' : 'Next',
                onTap: last ? () => Navigator.pop(context) : () => setState(() => _idx++)),
          ),
        ],
      ),
      children: [
        Text('Question ${_idx + 1} of ${widget.questions.length} · $score correct · ${q.topic}',
            style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w700, color: C.muted)),
        const SizedBox(height: 12),
        QuestionView(q: q, chosen: _answers[_idx], reveal: _answers[_idx] != null, onChoose: _choose),
      ],
    );
  }
}
