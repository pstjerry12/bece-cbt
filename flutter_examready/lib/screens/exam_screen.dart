import 'dart:async';
import 'dart:math';

import 'package:material_ui/material_ui.dart';
import 'package:examready_junior_waec/data/questions_data.dart';
import 'package:examready_junior_waec/models/question_model.dart';
import 'package:examready_junior_waec/store/store.dart';
import 'package:examready_junior_waec/theme.dart';
import 'package:examready_junior_waec/widgets/common.dart';
import 'package:examready_junior_waec/widgets/question_view.dart';
import 'review_screen.dart';

const subjectsPerMock = 4;
const qPerSubject = 15;
const secondsPerSubject = 3600; // 1 hour per subject, BECE-style

/// 10 Easy, 3 Medium and 2 Hard questions, the same mix as the web app.
List<Question> mockQuestions(List<Question> bank, Random random) {
  final picked = <Question>[];
  for (final (level, n) in const [('Easy', 10), ('Medium', 3), ('Hard', 2)]) {
    final pool = bank.where((q) => q.difficulty == level).toList()..shuffle(random);
    picked.addAll(pool.take(n));
  }
  if (picked.length < qPerSubject) {
    final rest = bank.where((q) => !picked.contains(q)).toList()..shuffle(random);
    picked.addAll(rest.take(qPerSubject - picked.length));
  }
  return picked..shuffle(random);
}

class MockSub {
  final String slug;
  final SubjectBank bank;
  final List<Question> questions;
  final List<int?> answers; // chosen option index, null = unanswered

  MockSub(this.slug, this.bank, this.questions)
      : answers = List<int?>.filled(questions.length, null);

  int get answered => answers.where((a) => a != null).length;

  int get correct => [
        for (int i = 0; i < questions.length; i++)
          if (answers[i] == questions[i].correctIndex) i
      ].length;
}

/// Mock exam: setup, then the timed paper, then the result.
class ExamScreen extends StatefulWidget {
  const ExamScreen({super.key});

  @override
  State<ExamScreen> createState() => _ExamScreenState();
}

class _ExamScreenState extends State<ExamScreen> {
  final List<String> _chosen = [];
  List<MockSub> _subs = [];
  bool _finished = false;
  bool _timeUp = false;
  int _sub = 0;
  int _idx = 0;
  DateTime _end = DateTime.now();
  Timer? _timer;

  bool get _running => _subs.isNotEmpty && !_finished;

  // Counted from the end time, so leaving the app does not pause the clock.
  int get _secondsLeft => max(0, _end.difference(DateTime.now()).inSeconds);

  @override
  void dispose() {
    _timer?.cancel();
    super.dispose();
  }

  void _start() {
    final random = Random();
    setState(() {
      _subs = [
        for (final slug in _chosen)
          MockSub(slug, QuestionsData.bankFor(slug)!,
              mockQuestions(QuestionsData.bankFor(slug)!.questions, random)),
      ];
      _sub = 0;
      _idx = 0;
      _finished = false;
      _timeUp = false;
      _end = DateTime.now().add(Duration(seconds: _subs.length * secondsPerSubject));
    });
    _timer = Timer.periodic(const Duration(seconds: 1), (_) {
      if (_secondsLeft == 0) {
        _finish(timeUp: true);
      } else {
        setState(() {});
      }
    });
  }

  void _finish({bool timeUp = false}) {
    if (!_running) return;
    _timer?.cancel();
    // Close any open dialog or subject list before showing the result.
    final route = ModalRoute.of(context);
    Navigator.popUntil(context, (r) => r == route);

    final perSubject = <Map<String, dynamic>>[];
    int total = 0, correct = 0;
    for (final s in _subs) {
      for (int i = 0; i < s.questions.length; i++) {
        final a = s.answers[i];
        if (a == null) continue;
        final q = s.questions[i];
        Store.recordAnswer(s.slug, q.id.toString(), q.topic, a == q.correctIndex);
      }
      total += s.questions.length;
      correct += s.correct;
      perSubject.add({
        'slug': s.slug,
        'name': s.bank.display,
        'pct': (s.correct / s.questions.length * 100).round(),
        'c': s.correct,
        'n': s.questions.length,
      });
    }
    Store.recordMockResult((correct / total * 100).roundToDouble(), perSubject);
    setState(() {
      _finished = true;
      _timeUp = timeUp;
    });
  }

  Future<bool> _confirm(String title, String body, String yes) async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        title: Text(title),
        content: Text(body),
        actions: [
          TextButton(onPressed: () => Navigator.pop(context, false), child: const Text('No, go back')),
          FilledButton(onPressed: () => Navigator.pop(context, true), child: Text(yes)),
        ],
      ),
    );
    return ok == true;
  }

  Future<void> _submit() async {
    final done = _subs.fold<int>(0, (sum, s) => sum + s.answered);
    final ok = await _confirm(
        'Submit your exam?',
        'You answered $done of ${_subs.length * qPerSubject} questions. You cannot change your answers after you submit.',
        'Yes, submit');
    if (ok && mounted) _finish();
  }

  Future<void> _leave() async {
    final ok = await _confirm('Leave the exam?', 'Your answers in this mock will be lost.', 'Yes, leave');
    if (ok && mounted && _running) {
      _timer?.cancel();
      Navigator.pop(context);
    }
  }

  @override
  Widget build(BuildContext context) {
    return PopScope(
      canPop: !_running,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop) _leave();
      },
      child: _finished ? _result() : (_running ? _paper() : _setup()),
    );
  }

  Widget _setup() {
    final full = _chosen.length == subjectsPerMock;
    return AppPage(
      title: 'Mock exam',
      footer: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Text('Total time: ${_chosen.length} ${_chosen.length == 1 ? 'hour' : 'hours'}',
              style: const TextStyle(color: C.muted)),
          const SizedBox(height: 8),
          AppButton('Start mock exam', onTap: full ? _start : null),
        ],
      ),
      children: [
        Container(
          padding: const EdgeInsets.all(14),
          decoration: BoxDecoration(color: C.note, borderRadius: BorderRadius.circular(12)),
          child: const Text('15 questions per subject, 1 hour per subject. Explanations come after you submit.',
              style: TextStyle(fontSize: 15, height: 1.4)),
        ),
        Label('Tick $subjectsPerMock subjects · ${_chosen.length} of $subjectsPerMock chosen'),
        Material(
          color: Colors.white,
          borderRadius: BorderRadius.circular(14),
          clipBehavior: Clip.antiAlias,
          child: Column(
            children: [
              for (final s in QuestionsData.subjects)
                CheckboxListTile(
                  controlAffinity: ListTileControlAffinity.leading,
                  title: Text(s['display'] as String),
                  value: _chosen.contains(s['slug']),
                  onChanged: full && !_chosen.contains(s['slug'])
                      ? null
                      : (on) => setState(() {
                            final slug = s['slug'] as String;
                            on == true ? _chosen.add(slug) : _chosen.remove(slug);
                          }),
                ),
            ],
          ),
        ),
      ],
    );
  }

  Widget _paper() {
    final sub = _subs[_sub];
    final left = _secondsLeft;
    final time =
        '${left ~/ 3600}:${(left % 3600 ~/ 60).toString().padLeft(2, '0')}:${(left % 60).toString().padLeft(2, '0')}';
    return Scaffold(
      appBar: AppBar(
        backgroundColor: C.navy,
        foregroundColor: Colors.white,
        toolbarHeight: 68,
        title: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text('TIME LEFT',
                style: TextStyle(fontSize: 12, color: C.onNavy, fontWeight: FontWeight.w600)),
            Text(time,
                style: heading(22, color: Colors.white)
                    .copyWith(fontFeatures: const [FontFeature.tabularFigures()])),
          ],
        ),
        actions: [
          Padding(
            padding: const EdgeInsets.only(right: 12),
            child: FilledButton(
              style: FilledButton.styleFrom(backgroundColor: C.gold, foregroundColor: C.navy),
              onPressed: _submit,
              child: const Text('Submit', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
            ),
          ),
        ],
      ),
      body: SafeArea(
        top: false,
        child: Column(
          children: [
            Expanded(
              child: ListView(
                key: ValueKey('$_sub-$_idx'),
                padding: const EdgeInsets.all(16),
                children: [
                  Picker<int>(
                    value: _sub,
                    items: [for (int i = 0; i < _subs.length; i++) i],
                    caption: 'SUBJECT ${_sub + 1} OF ${_subs.length} · tap to change',
                    label: (i) => _subs[i].bank.display,
                    detail: (i) => '${_subs[i].answered}/$qPerSubject done',
                    onPick: (i) => setState(() {
                      _sub = i;
                      _idx = 0;
                    }),
                  ),
                  const SizedBox(height: 14),
                  Text('Question ${_idx + 1} of ${sub.questions.length}',
                      style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w700, color: C.muted)),
                  const SizedBox(height: 10),
                  QuestionView(
                    q: sub.questions[_idx],
                    chosen: sub.answers[_idx],
                    onChoose: (i) => setState(() => sub.answers[_idx] = i),
                  ),
                  const SizedBox(height: 4),
                  Row(
                    children: [
                      Expanded(
                        child: AppButton('Previous',
                            outlined: true, onTap: _idx == 0 ? null : () => setState(() => _idx--)),
                      ),
                      const SizedBox(width: 12),
                      Expanded(
                        child: AppButton('Next',
                            onTap: _idx == sub.questions.length - 1 ? null : () => setState(() => _idx++)),
                      ),
                    ],
                  ),
                ],
              ),
            ),
            _numberGrid(sub),
          ],
        ),
      ),
    );
  }

  Widget _numberGrid(MockSub sub) {
    return Container(
      color: Colors.white,
      padding: const EdgeInsets.fromLTRB(16, 8, 16, 10),
      child: GridView.count(
        crossAxisCount: 8,
        mainAxisSpacing: 6,
        crossAxisSpacing: 6,
        childAspectRatio: 1,
        shrinkWrap: true,
        padding: EdgeInsets.zero,
        physics: const NeverScrollableScrollPhysics(),
        children: [
          for (int i = 0; i < sub.questions.length; i++)
            Material(
              color: sub.answers[i] != null ? C.green : Colors.white,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(8),
                side: BorderSide(
                  color: i == _idx ? C.gold : (sub.answers[i] != null ? C.green : C.edge),
                  width: i == _idx ? 3 : 2,
                ),
              ),
              clipBehavior: Clip.antiAlias,
              child: InkWell(
                onTap: () => setState(() => _idx = i),
                child: Center(
                  child: Text('${i + 1}',
                      style: TextStyle(
                          fontWeight: FontWeight.w700,
                          color: sub.answers[i] != null ? Colors.white : C.ink)),
                ),
              ),
            ),
        ],
      ),
    );
  }

  Widget _result() {
    final total = _subs.length * qPerSubject;
    final correct = _subs.fold<int>(0, (sum, s) => sum + s.correct);
    final pct = (correct / total * 100).round();
    final grade = gradeFor(pct.toDouble());
    final mistakes = [
      for (final s in _subs)
        for (int i = 0; i < s.questions.length; i++)
          if (s.answers[i] != s.questions[i].correctIndex)
            ReviewItem(s.bank.display, s.questions[i], s.answers[i])
    ];
    return AppPage(
      title: _timeUp ? 'Time is up' : 'Mock exam complete',
      footer: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          if (mistakes.isNotEmpty) ...[
            AppButton('Review my mistakes',
                onTap: () => Navigator.push(
                    context,
                    MaterialPageRoute(
                        builder: (_) => ReviewScreen(title: 'My mistakes', items: mistakes)))),
            const SizedBox(height: 10),
          ],
          AppButton('Back home', outlined: true, onTap: () => Navigator.pop(context)),
        ],
      ),
      children: [
        Container(
          padding: const EdgeInsets.all(22),
          decoration: BoxDecoration(color: C.navy, borderRadius: BorderRadius.circular(16)),
          child: Column(
            children: [
              SizedBox(
                width: 132,
                height: 132,
                child: Stack(
                  fit: StackFit.expand,
                  children: [
                    CircularProgressIndicator(
                        value: pct / 100, strokeWidth: 12, color: C.gold, backgroundColor: Colors.white24),
                    Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Text('$pct%', style: heading(30, color: Colors.white, weight: FontWeight.w800)),
                        Text('$correct of $total', style: const TextStyle(fontSize: 12, color: C.onNavy)),
                      ],
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 14),
              Text('Grade estimate: ${grade.grade} (${grade.label})',
                  textAlign: TextAlign.center, style: heading(20, color: Colors.white)),
              Text(grade.note,
                  textAlign: TextAlign.center, style: const TextStyle(color: C.onNavy)),
            ],
          ),
        ),
        const Label('By subject'),
        for (final s in _subs)
          Container(
            margin: const EdgeInsets.only(bottom: 10),
            padding: const EdgeInsets.all(14),
            decoration: BoxDecoration(color: Colors.white, borderRadius: BorderRadius.circular(12)),
            child: Column(
              children: [
                Row(
                  children: [
                    Expanded(child: Text(s.bank.display, style: const TextStyle(fontWeight: FontWeight.w600))),
                    Text('${s.correct} / ${s.questions.length}',
                        style: const TextStyle(fontWeight: FontWeight.w600)),
                  ],
                ),
                const SizedBox(height: 8),
                LinearProgressIndicator(
                  value: s.correct / s.questions.length,
                  minHeight: 6,
                  borderRadius: BorderRadius.circular(9),
                  color: s.correct / s.questions.length >= 0.7 ? C.green : C.amber,
                  backgroundColor: C.line,
                ),
              ],
            ),
          ),
      ],
    );
  }
}
