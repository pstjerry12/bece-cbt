import 'package:material_ui/material_ui.dart';
import 'package:examready_junior_waec/data/questions_data.dart';
import 'package:examready_junior_waec/store/store.dart';
import 'package:examready_junior_waec/theme.dart';
import 'package:examready_junior_waec/widgets/common.dart';
import 'about_screen.dart';
import 'exam_screen.dart';
import 'practice_screen.dart';
import 'progress_screen.dart';
import 'review_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  String _slug = 'mathematics';
  bool _ready = false;

  @override
  void initState() {
    super.initState();
    QuestionsData.loadAll().then((_) {
      if (!mounted) return;
      setState(() {
        if (QuestionsData.bankFor(_slug) == null) {
          _slug = QuestionsData.subjects.first['slug'] as String;
        }
        _ready = true;
      });
    });
  }

  /// Opens a screen, then refreshes so the missed count stays current.
  Future<void> _open(Widget screen) async {
    await Navigator.push(context, MaterialPageRoute(builder: (_) => screen));
    if (mounted) setState(() {});
  }

  @override
  Widget build(BuildContext context) {
    final missed = _ready ? missedQuestions().length : 0;
    return Scaffold(
      body: SingleChildScrollView(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            _header(context),
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 2, 16, 24),
              child: !_ready
                  ? const Padding(
                      padding: EdgeInsets.all(48),
                      child: Center(child: CircularProgressIndicator()),
                    )
                  : Column(
                      crossAxisAlignment: CrossAxisAlignment.stretch,
                      children: [
                        const Label('Your subject'),
                        Picker<String>(
                          value: _slug,
                          items: [for (final s in QuestionsData.subjects) s['slug'] as String],
                          label: (slug) => QuestionsData.bankFor(slug)!.display,
                          onPick: (slug) => setState(() => _slug = slug),
                        ),
                        const SizedBox(height: 16),
                        _BigButton('Practise', 'Answers explained as you go',
                            color: C.navy,
                            textColor: Colors.white,
                            subColor: C.onNavy,
                            onTap: () => _open(PracticeSetupScreen(slug: _slug))),
                        const SizedBox(height: 14),
                        _BigButton('Mock exam', 'Timed, just like the real CBT',
                            color: C.gold,
                            textColor: C.navy,
                            subColor: C.navy,
                            onTap: () => _open(const ExamScreen())),
                        const SizedBox(height: 14),
                        _BigButton('My results', 'Scores and weak topics',
                            color: Colors.white,
                            textColor: C.ink,
                            subColor: C.muted,
                            onTap: () => _open(const ProgressScreen())),
                        const SizedBox(height: 28),
                        if (missed > 0) ...[
                          _missedButton(missed),
                          const SizedBox(height: 16),
                        ],
                        TextButton(
                          onPressed: () => _open(const AboutScreen()),
                          child: const Text('Official sources · About · Privacy'),
                        ),
                        const Text(
                          'Independent practice app. Not affiliated with any government agency or examination body.',
                          textAlign: TextAlign.center,
                          style: TextStyle(fontSize: 12, color: C.muted, height: 1.4),
                        ),
                      ],
                    ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _header(BuildContext context) {
    return Container(
      color: C.navy,
      padding: EdgeInsets.fromLTRB(20, MediaQuery.of(context).padding.top + 18, 20, 22),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Container(
                width: 40,
                height: 40,
                padding: const EdgeInsets.all(7),
                decoration: BoxDecoration(color: C.gold, borderRadius: BorderRadius.circular(10)),
                child: GridView.count(
                  crossAxisCount: 2,
                  mainAxisSpacing: 4,
                  crossAxisSpacing: 4,
                  padding: EdgeInsets.zero,
                  physics: const NeverScrollableScrollPhysics(),
                  children: [
                    for (int i = 0; i < 4; i++)
                      DecoratedBox(
                        decoration: BoxDecoration(
                          shape: BoxShape.circle,
                          color: i == 3 ? C.navy : null,
                          border: Border.all(color: C.navy, width: 2.5),
                        ),
                      ),
                  ],
                ),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text('ExamReady', style: heading(18, color: Colors.white)),
                    const Text('Junior WAEC · BECE practice',
                        style: TextStyle(fontSize: 13, color: C.onNavy)),
                  ],
                ),
              ),
            ],
          ),
          const SizedBox(height: 14),
          Text('What do you want to do today?', style: heading(26, color: Colors.white)),
        ],
      ),
    );
  }

  Widget _missedButton(int count) {
    return Material(
      color: C.redBg,
      borderRadius: BorderRadius.circular(16),
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: () => _open(ReviewScreen(title: 'Questions I got wrong', items: missedQuestions())),
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 14),
          child: Row(
            children: [
              const Expanded(
                child: Text('Questions I got wrong',
                    style: TextStyle(fontSize: 16, fontWeight: FontWeight.w700, color: Color(0xFF8C1D18))),
              ),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 4),
                decoration: BoxDecoration(color: C.red, borderRadius: BorderRadius.circular(99)),
                child: Text('$count', style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w700)),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// Questions the pupil last answered wrongly, across all subjects.
List<ReviewItem> missedQuestions() {
  final missed = Store.state['missed'] as Map<String, dynamic>;
  final items = <ReviewItem>[];
  for (final entry in missed.entries) {
    final bank = QuestionsData.bankFor(entry.key);
    if (bank == null) continue;
    final ids = {for (final id in entry.value as List<dynamic>) id.toString()};
    for (final q in bank.questions) {
      if (ids.contains(q.id.toString())) items.add(ReviewItem(bank.display, q, null));
    }
  }
  return items;
}

class _BigButton extends StatelessWidget {
  final String title;
  final String subtitle;
  final Color color;
  final Color textColor;
  final Color subColor;
  final VoidCallback onTap;
  const _BigButton(this.title, this.subtitle,
      {required this.color, required this.textColor, required this.subColor, required this.onTap});

  @override
  Widget build(BuildContext context) {
    return Material(
      color: color,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
        side: color == Colors.white ? const BorderSide(color: C.line, width: 2) : BorderSide.none,
      ),
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: onTap,
        child: Padding(
          padding: const EdgeInsets.all(18),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(title, style: TextStyle(fontSize: 19, fontWeight: FontWeight.w700, color: textColor)),
              Text(subtitle, style: TextStyle(fontSize: 14, color: subColor)),
            ],
          ),
        ),
      ),
    );
  }
}
