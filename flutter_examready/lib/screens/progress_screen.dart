import 'package:material_ui/material_ui.dart';
import 'package:examready_junior_waec/data/questions_data.dart';
import 'package:examready_junior_waec/screens/exam_screen.dart' show gradeFor;
import 'package:examready_junior_waec/store/store.dart';

class ProgressScreen extends StatefulWidget {
  const ProgressScreen({super.key});

  @override
  State<ProgressScreen> createState() => _ProgressScreenState();
}

class _ProgressScreenState extends State<ProgressScreen> {
  String? _open;

  @override
  void initState() {
    super.initState();
    QuestionsData.loadAll();
  }

  @override
  Widget build(BuildContext context) {
    final subjects = QuestionsData.subjects;
    final best = Store.state['bestMock'];

    return Scaffold(
      appBar: AppBar(title: const Text('My Progress')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          // Streak pill
          Align(
            alignment: Alignment.centerLeft,
            child: Container(
              padding:
                  const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
              decoration: BoxDecoration(
                color: const Color(0xFFf5a623).withValues(alpha: 0.15),
                borderRadius: BorderRadius.circular(20),
                border:
                    Border.all(color: const Color(0xFFf5a623), width: 1),
              ),
              child: Text(
                '🔥 ${Store.streak} ${Store.streak == 1 ? 'Day' : 'Days'}',
                style: const TextStyle(
                    color: Color(0xFFb87a0a),
                    fontWeight: FontWeight.bold,
                    fontSize: 13),
              ),
            ),
          ),
          const SizedBox(height: 16),
          // Stat cards
          Row(
            children: [
              _StatCard(
                  label: 'Quizzes', value: '${Store.quizzes}'),
              const SizedBox(width: 8),
              _StatCard(label: 'Questions', value: '${Store.questionsAsked}'),
              const SizedBox(width: 8),
              _StatCard(
                  label: 'Study Time',
                  value: '${Store.studyMin.round()} min'),
            ],
          ),
          const SizedBox(height: 16),
          // Last mock summary
          if (best is Map<String, dynamic>)
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: BorderRadius.circular(12),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text('Last mock',
                      style:
                          TextStyle(fontWeight: FontWeight.bold, fontSize: 14)),
                  const SizedBox(height: 8),
                  Wrap(
                    spacing: 6,
                    runSpacing: 6,
                    children: [
                      for (final p in (best['perSubject']
                          as List<dynamic>? ?? const <dynamic>[]))
                        _MockPill(p as Map<String, dynamic>),
                    ],
                  ),
                ],
              ),
            ),
          const SizedBox(height: 16),
          // Learning curve
          if (Store.mockHistory.length >= 2)
            const _LearningCurve(),
          const SizedBox(height: 16),
          // By subject
          const Text('By subject',
              style: TextStyle(fontSize: 18, fontWeight: FontWeight.w600)),
          const SizedBox(height: 8),
          for (final s in subjects)
            _SubjectRow(
              slug: s['slug'] as String,
              display: s['display'] as String,
              open: _open == s['slug'],
              onTap: () => setState(() =>
                  _open = _open == s['slug'] ? null : s['slug'] as String),
            ),
          const SizedBox(height: 12),
          const Text(
            'Grade estimate: A ≥90 · B ≥80 · C ≥70 · D ≥60 · E ≥50 (pass) · F <50. Based on your answers so far.',
            style: TextStyle(fontSize: 12, color: Colors.grey, height: 1.4),
          ),
          const SizedBox(height: 16),
          TextButton(
            onPressed: () async {
              final ok = await showDialog<bool>(
                context: context,
                builder: (_) => AlertDialog(
                  title: const Text('Reset local progress?'),
                  content: const Text(
                      'This clears all scores, streaks and topic stats on this device.'),
                  actions: [
                    TextButton(
                        onPressed: () => Navigator.pop(context, false),
                        child: const Text('Cancel')),
                    TextButton(
                        onPressed: () => Navigator.pop(context, true),
                        child: const Text('Reset')),
                  ],
                ),
              );
              if (ok == true) {
                await Store.resetAll();
                if (mounted) setState(() {});
              }
            },
            child: const Text('Reset local progress',
                style: TextStyle(color: Color(0xFFe4572e))),
          ),
        ],
      ),
    );
  }
}

class _StatCard extends StatelessWidget {
  final String label;
  final String value;
  const _StatCard({required this.label, required this.value});

  @override
  Widget build(BuildContext context) {
    return Expanded(
      child: Container(
        padding: const EdgeInsets.all(12),
        decoration: BoxDecoration(
          color: Colors.white,
          borderRadius: BorderRadius.circular(12),
          border: Border.all(color: Colors.grey.shade200),
        ),
        child: Column(
          children: [
            Text(value,
                style: const TextStyle(
                    fontSize: 22,
                    fontWeight: FontWeight.bold,
                    color: Color(0xFF0D9488))),
            Text(label,
                style:
                    const TextStyle(fontSize: 11, color: Colors.grey)),
          ],
        ),
      ),
    );
  }
}

class _MockPill extends StatelessWidget {
  final Map<String, dynamic> p;
  const _MockPill(this.p);

  @override
  Widget build(BuildContext context) {
    final g = gradeFor((p['pct'] as num).toDouble());
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
      decoration: BoxDecoration(
        color: const Color(0xFF0D9488).withValues(alpha: 0.08),
        borderRadius: BorderRadius.circular(10),
      ),
      child: Text(
        '${p['name']} ${p['c']}/${p['n']} (${p['pct']}%) · ${g.grade}',
        style: const TextStyle(fontSize: 11, color: Color(0xFF0D9488)),
      ),
    );
  }
}

class _SubjectRow extends StatelessWidget {
  final String slug;
  final String display;
  final bool open;
  final VoidCallback onTap;

  const _SubjectRow({
    required this.slug,
    required this.display,
    required this.open,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    final pct = Store.subjectScore(slug);
    final hasData = pct > 0;
    final g = hasData ? gradeFor(pct) : null;
    final tstats = Store.topicStats(slug);

    return Container(
      margin: const EdgeInsets.only(bottom: 8),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: Colors.grey.shade200),
      ),
      child: Column(
        children: [
          InkWell(
            onTap: onTap,
            child: Padding(
              padding:
                  const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
              child: Row(
                children: [
                  Expanded(child: Text(display,
                      style: const TextStyle(
                          fontWeight: FontWeight.bold, fontSize: 14))),
                  hasData
                      ? Text('${pct.round()}% · ${g!.grade}',
                          style: const TextStyle(
                              color: Color(0xFF0D9488),
                              fontWeight: FontWeight.bold,
                              fontSize: 13))
                      : Text('no data',
                          style:
                              TextStyle(color: Colors.grey.shade400, fontSize: 13)),
                  const SizedBox(width: 8),
                  Icon(open ? Icons.expand_more : Icons.chevron_right,
                      size: 18, color: Colors.grey),
                ],
              ),
            ),
          ),
          if (open)
            Padding(
              padding: const EdgeInsets.all(12),
              child: tstats.isEmpty
                  ? const Text(
                      'Answer some questions to see topic breakdown.',
                      style: TextStyle(fontSize: 13, color: Colors.grey),
                    )
                  : Column(
                      children: [
                        for (final t in tstats)
                          Padding(
                            padding: const EdgeInsets.symmetric(vertical: 4),
                            child: Row(
                              children: [
                                SizedBox(
                                  width: 160,
                                  child: Text('${t['topic']}  (${t['correct']}/${t['total']})',
                                      style:
                                          const TextStyle(fontSize: 12)),
                                ),
                                Expanded(
                                  child: ClipRRect(
                                    borderRadius: BorderRadius.circular(4),
                                    child: LinearProgressIndicator(
                                      value: (t['pct'] as int) / 100,
                                      backgroundColor: Colors.grey.shade200,
                                      color: (t['pct'] as int) >= 70
                                          ? const Color(0xFF14B8A6)
                                          : (t['pct'] as int) >= 45
                                              ? const Color(0xFFf5a623)
                                              : const Color(0xFFe4572e),
                                      minHeight: 6,
                                    ),
                                  ),
                                ),
                                SizedBox(
                                    width: 44,
                                    child: Text('${t['pct']}%',
                                        textAlign: TextAlign.right,
                                        style: const TextStyle(
                                            fontSize: 12,
                                            fontWeight: FontWeight.bold))),
                              ],
                            ),
                          ),
                      ],
                    ),
            ),
        ],
      ),
    );
  }
}

/// "Learning Curve" line chart — mock score over time.
class _LearningCurve extends StatelessWidget {
  const _LearningCurve();

  @override
  Widget build(BuildContext context) {
    final history = Store.mockHistory;
    const W = 300.0, H = 120.0;

    List<Offset> pts = [
      for (int i = 0; i < history.length; i++)
        Offset(
          20 + (i / (history.length - 1)) * (300.0 - 40),
          120.0 - 20 -
              ((history[i]['scorePct'] as num).toDouble() / 100) * 80,
        ),
    ];

    final area = Path()
      ..moveTo(pts.first.dx, 100)
      ..lineTo(pts.first.dx, pts.first.dy);
    for (final p in pts.skip(1)) {
      area.lineTo(p.dx, p.dy);
    }
    area
      ..lineTo(pts.last.dx, 100)
      ..close();

    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(12),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text('Learning Curve',
              style: TextStyle(fontWeight: FontWeight.w600, fontSize: 15)),
          const SizedBox(height: 8),
          SizedBox(
            height: H + 10,
            child: CustomPaint(
              size: Size(W, H),
              painter: _CurvePainter(pts: pts, area: area),
            ),
          ),
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              const Text('Mock 1',
                  style: TextStyle(fontSize: 10, color: Colors.grey)),
              Text('Mock ${history.length}',
                  style: const TextStyle(fontSize: 10, color: Colors.grey)),
            ],
          ),
          const SizedBox(height: 4),
          Text(
            'Mock score trend · latest: ${history.last['scorePct'].toInt()}%',
            style: const TextStyle(fontSize: 11, color: Colors.grey),
          ),
        ],
      ),
    );
  }
}

class _CurvePainter extends CustomPainter {
  final List<Offset> pts;
  final Path area;
  _CurvePainter({required this.pts, required this.area});

  @override
  void paint(Canvas canvas, Size size) {
    final teal = const Color(0xFF0D9488);
    final gridPaint = Paint()
      ..color = Colors.grey.shade300
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1;
    final linePaint = Paint()
      ..color = teal
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2.5;
    final dotPaint = Paint()..color = teal;
    final areaPaint = Paint()..color = const Color(0xFF14B8A6).withValues(alpha: 0.2);

    // 50% gridline
    final y50 = 80.0;
    canvas.drawLine(const Offset(20, 0), const Offset(20, 120), gridPaint);
    canvas.drawLine(Offset(20, y50), Offset(280, y50), gridPaint);

    canvas.drawPath(area, areaPaint);
    // draw line
    final line = Path()..moveTo(pts.first.dx, pts.first.dy);
    for (final p in pts.skip(1)) {
      line.lineTo(p.dx, p.dy);
    }
    canvas.drawPath(line, linePaint);
    for (final p in pts) {
      canvas.drawCircle(p, 3, dotPaint);
    }
  }

  @override
  bool shouldRepaint(covariant CustomPainter oldDelegate) => true;
}
