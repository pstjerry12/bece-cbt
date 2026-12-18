import 'dart:async';
import 'dart:math';

import 'package:material_ui/material_ui.dart';
import 'package:examready_junior_waec/data/questions_data.dart';
import 'package:examready_junior_waec/models/question_model.dart';
import 'package:examready_junior_waec/store/store.dart';
import 'package:examready_junior_waec/widgets/question_card.dart';

class ExamScreen extends StatefulWidget {
  const ExamScreen({super.key});

  @override
  State<ExamScreen> createState() => _ExamScreenState();
}

class MockSub {
  final String slug;
  final SubjectBank bank;
  final List<Question> questions;
  final List<int?> answers; // chosen option index, null = unanswered

  MockSub(this.slug, this.bank, this.questions)
      : answers = List<int?>.filled(questions.length, null);
}

class _ExamScreenState extends State<ExamScreen> {
  static const int subjectsPerMock = 4;
  static const int qPerSubject = 15;
  static const int secondsPerSubject = 3600; // 1 hour per subject, BECE-style

  List<String> _chosen = [];
  String _stage = 'setup'; // setup | running | review
  List<MockSub> _subs = [];
  int _idx = 0;
  int _timeLeft = 0;
  Timer? _timer;
  List<Map<String, dynamic>> _perSubject = [];
  int _total = 0;
  int _correct = 0;
  int _pct = 0;
  bool _auto = false;

  @override
  void dispose() {
    _timer?.cancel();
    super.dispose();
  }

  Future<void> _start() async {
    await QuestionsData.loadAll();
    final subs = <MockSub>[];
    for (final slug in _chosen) {
      final bank = QuestionsData.bankFor(slug)!;
      final pool = List<Question>.from(bank.questions)
        ..shuffle(Random(DateTime.now().microsecond));
      subs.add(MockSub(slug, bank, pool.sublist(0, qPerSubject)));
    }
    setState(() {
      _subs = subs;
      _idx = 0;
      _timeLeft = subs.length * secondsPerSubject;
      _stage = 'running';
    });
    _timer?.cancel();
    _timer = Timer.periodic(const Duration(seconds: 1), (_) {
      if (_timeLeft <= 1) {
        _finish(auto: true);
        return;
      }
      setState(() => _timeLeft--);
    });
  }

  void _answer(int i) {
    if (_stage != 'running' || _idx >= _flat().length) return;
    final f = _flat()[_idx];
    final q = f.q;
    f.sub.answers[f.qi] = i;
    Store.recordAnswer(f.sub.slug, q.id.toString(), q.topic, i == q.correctIndex);
    setState(() {
      _idx = _idx + 1 < _flat().length ? _idx + 1 : _idx;
    });
  }

  List<({MockSub sub, int qi, Question q})> _flat() =>
      [for (final s in _subs)
        for (int qi = 0; qi < s.questions.length; qi++)
          (sub: s, qi: qi, q: s.questions[qi])];

  void _finish({bool auto = false}) {
    if (_stage == 'review') return;
    _timer?.cancel();
    int total = 0, correct = 0;
    final perSubject = <Map<String, dynamic>>[];
    for (final s in _subs) {
      int c = 0;
      for (int qi = 0; qi < s.questions.length; qi++) {
        total++;
        if (s.answers[qi] == s.questions[qi].correctIndex) c++;
      }
      correct += c;
      perSubject.add({
        'slug': s.slug,
        'name': s.bank.display,
        'pct': (c / s.questions.length * 100).round(),
        'c': c,
        'n': s.questions.length,
      });
    }
    final pct = total > 0 ? (correct / total * 100).round() : 0;
    Store.recordMockResult(pct.toDouble(), perSubject);
    setState(() {
      _perSubject = perSubject;
      _total = total;
      _correct = correct;
      _pct = pct;
      _auto = auto;
      _stage = 'review';
      _idx = 0;
    });
  }

  void _reset() {
    setState(() {
      _stage = 'setup';
      _subs = [];
      _perSubject = [];
      _chosen = [];
    });
  }

  String get _mmss =>
      '${(_timeLeft ~/ 60).toString().padLeft(2, '0')}:${(_timeLeft % 60).toString().padLeft(2, '0')}';

  // --- stages ---

  Widget _setup(BuildContext context) {
    final subjects = QuestionsData.subjects;
    return Scaffold(
      appBar: AppBar(title: const Text('Timed CBT Mock')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              'Answer $qPerSubject questions in each of $subjectsPerMock subjects, one hour per subject — timed like the real exam. No explanations during the mock; they appear at review.',
              style: TextStyle(color: Colors.grey, height: 1.5),
            ),
            const SizedBox(height: 16),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                for (final s in subjects)
                  _Chip(
                    label: s['display'] as String,
                    on: _chosen.contains(s['slug']),
                    disabled:
                        !_chosen.contains(s['slug']) && _chosen.length >= subjectsPerMock,
                    onTap: () => setState(() {
                      final slug = s['slug'] as String;
                      if (_chosen.contains(slug)) {
                        _chosen.remove(slug);
                      } else if (_chosen.length < subjectsPerMock) {
                        _chosen.add(slug);
                      }
                    }),
                  ),
              ],
            ),
            const SizedBox(height: 12),
            Text(
              '$_chosen.length of $subjectsPerMock subjects selected — pick exactly $subjectsPerMock',
              style: const TextStyle(fontSize: 12, color: Colors.grey),
            ),
            const SizedBox(height: 16),
            SizedBox(
              width: double.infinity,
              child: ElevatedButton(
                onPressed: _chosen.length == subjectsPerMock ? _start : null,
                style:
                    ElevatedButton.styleFrom(padding: const EdgeInsets.all(14)),
                child: Text('Start mock · ${subjectsPerMock * secondsPerSubject ~/ 60} min',
                    style: const TextStyle(fontSize: 16)),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _running(BuildContext context) {
    final flat = _flat();
    final cur = _idx < flat.length ? flat[_idx] : null;
    return Scaffold(
      appBar: AppBar(
        title: Row(
          children: [
            const Icon(Icons.timer, size: 18),
            const SizedBox(width: 6),
            Text(_mmss,
                style: const TextStyle(fontWeight: FontWeight.bold, fontFeatures: [FontFeature.tabularFigures()])),
            const SizedBox(width: 12),
            Expanded(
              child: Text(
                cur != null
                    ? '${cur.sub.bank.display} · ${_idx + 1}/${flat.length}'
                    : 'All questions answered',
                overflow: TextOverflow.ellipsis,
                style: const TextStyle(fontSize: 13, color: Colors.white70),
              ),
            ),
          ],
        ),
      ),
      body: cur == null
          ? const Center(
              child: Text('All questions answered — finish when ready.'))
          : ListView(
              padding: const EdgeInsets.all(16),
              children: [
                QuestionCard(
                  q: cur.q,
                  showExplanation: false,
                  locked: true,
                  chosen: cur.sub.answers[cur.qi],
                  onAnswer: (i) => _answer(i),
                ),
                const SizedBox(height: 16),
                // Question navigation grid
                Container(
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(12),
                  ),
                  child: Wrap(
                    spacing: 6,
                    runSpacing: 6,
                    children: [
                      for (int i = 0; i < flat.length; i++)
                        Material(
                          color: i == _idx
                              ? const Color(0xFF0D9488)
                              : flat[i].sub.answers[flat[i].qi] != null
                                  ? const Color(0xFF14B8A6).withValues(alpha: 0.3)
                                  : Colors.transparent,
                          borderRadius: BorderRadius.circular(6),
                          child: InkWell(
                            borderRadius: BorderRadius.circular(6),
                            onTap: () => setState(() => _idx = i),
                            child: Padding(
                              padding: const EdgeInsets.symmetric(
                                  horizontal: 8, vertical: 6),
                              child: Text(
                                '${i + 1}',
                                style: TextStyle(
                                    fontSize: 12,
                                    color: i == _idx
                                        ? Colors.white
                                        : Colors.black87),
                              ),
                            ),
                          ),
                        ),
                    ],
                  ),
                ),
                const SizedBox(height: 16),
                SizedBox(
                  width: double.infinity,
                  child: ElevatedButton(
                    onPressed: () => _finish(),
                    style: ElevatedButton.styleFrom(
                        padding: const EdgeInsets.all(14)),
                    child:
                        const Text('Finish & review', style: TextStyle(fontSize: 16)),
                  ),
                ),
              ],
            ),
    );
  }

  Widget _review(BuildContext context) {
    final g = gradeFor(_pct.toDouble());
    return Scaffold(
      appBar: AppBar(title: const Text('Mock Review')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          // Result card
          Container(
            padding: const EdgeInsets.all(24),
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(16),
              border: Border.all(color: const Color(0xFF0D9488)),
            ),
            child: Column(
              children: [
                Text('$_pct%',
                    style: const TextStyle(
                        fontSize: 48,
                        fontWeight: FontWeight.bold,
                        color: Color(0xFF0D9488))),
                Text(
                  '$_correct of $_total correct'
                      '${_auto ? ' (time expired)' : ''}',
                  style: const TextStyle(color: Colors.grey),
                ),
                const SizedBox(height: 10),
                Row(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Text(g.grade,
                        style: const TextStyle(
                            fontSize: 28,
                            fontWeight: FontWeight.bold,
                            color: Color(0xFF0D9488))),
                    const SizedBox(width: 8),
                    Text(
                        '${g.label} — ${g.note}',
                        style: const TextStyle(color: Colors.grey)),
                  ],
                ),
              ],
            ),
          ),
          const SizedBox(height: 16),
          // Per-subject
          if (_perSubject.isNotEmpty)
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.circular(12)),
              child: Column(
                children: [
                  for (final p in _perSubject)
                    Padding(
                      padding: const EdgeInsets.symmetric(vertical: 6),
                      child: Row(
                        children: [
                          Expanded(
                              child: Text(p['name'] as String,
                                  style: const TextStyle(
                                      fontWeight: FontWeight.bold,
                                      fontSize: 14))),
                          Text('${p['c']}/${p['n']} (${p['pct']}%)',
                              style:
                                  const TextStyle(color: Colors.grey, fontSize: 13)),
                          const SizedBox(width: 8),
                          Text(
                            gradeFor((p['pct'] as num).toDouble()).grade,
                            style: const TextStyle(
                                color: Color(0xFF0D9488),
                                fontWeight: FontWeight.bold),
                          ),
                        ],
                      ),
                    ),
                ],
              ),
            ),
          const SizedBox(height: 16),
          const Text('Answer review',
              style: TextStyle(fontSize: 18, fontWeight: FontWeight.w600)),
          const SizedBox(height: 8),
          for (final s in _subs)
            for (int qi = 0; qi < s.questions.length; qi++)
              QuestionCard(
                q: s.questions[qi],
                subjectSlug: s.slug,
                locked: true,
                chosen: s.answers[qi],
              ),
          const SizedBox(height: 24),
          SizedBox(
            width: double.infinity,
            child: OutlinedButton(
              onPressed: _reset,
              style: OutlinedButton.styleFrom(
                  padding: const EdgeInsets.all(14),
                  side: const BorderSide(color: Color(0xFF0D9488))),
              child: const Text('New mock',
                  style: TextStyle(
                      fontSize: 16, color: Color(0xFF0D9488))),
            ),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    switch (_stage) {
      case 'running':
        return _running(context);
      case 'review':
        return _review(context);
      default:
        return _setup(context);
    }
  }
}

class _Chip extends StatelessWidget {
  final String label;
  final bool on;
  final bool disabled;
  final VoidCallback onTap;
  const _Chip({required this.label, required this.on, required this.onTap, this.disabled = false});

  @override
  Widget build(BuildContext context) {
    return Material(
      color: on ? const Color(0xFF0D9488) : Colors.white,
      borderRadius: BorderRadius.circular(20),
      child: InkWell(
        borderRadius: BorderRadius.circular(20),
        onTap: disabled ? null : onTap,
        child: Container(
          padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(20),
            border: Border.all(color: on ? const Color(0xFF0D9488) : Colors.grey.shade300),
          ),
          child: Text(label,
              style: TextStyle(
                  color: on ? Colors.white : Colors.black87,
                  fontSize: 13,
                  fontWeight: on ? FontWeight.bold : null)),
        ),
      ),
    );
  }
}

/// Grade bands matching React data.js gradeFor (input: 0–100).
({String grade, String label, String note}) gradeFor(double pct) {
  if (pct >= 90) return (grade: 'A', label: 'Excellent', note: 'Distinction level');
  if (pct >= 80) return (grade: 'B', label: 'Very Good', note: 'High credit');
  if (pct >= 70) return (grade: 'C', label: 'Good', note: 'Solid credit');
  if (pct >= 60) return (grade: 'D', label: 'Credit', note: 'Above pass mark');
  if (pct >= 50) return (grade: 'E', label: 'Pass', note: 'Above the 50% pass line');
  if (pct >= 40) {
    return (grade: 'F5–F6', label: 'Marginal', note: 'Below pass — keep drilling weak topics');
  }
  return (grade: 'F7', label: 'Fail', note: 'Below 40% — use Learn mode to rebuild basics');
}
