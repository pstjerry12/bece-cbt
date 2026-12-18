import 'package:material_ui/material_ui.dart';
import 'package:examready_junior_waec/data/questions_data.dart';
import 'package:examready_junior_waec/models/question_model.dart';
import 'package:examready_junior_waec/store/store.dart';
import 'package:examready_junior_waec/widgets/question_card.dart';

class DrillScreen extends StatefulWidget {
  const DrillScreen({super.key});

  @override
  State<DrillScreen> createState() => _DrillScreenState();
}

class _DrillScreenState extends State<DrillScreen> {
  static const _counts = [10, 25, 50];

  String? _slug;
  String? _topic; // null = all topics
  int _count = 10;
  SubjectBank? _subject;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    await QuestionsData.loadAll();
    if (!mounted) return;
    _slug = QuestionsData.subjects.isNotEmpty
        ? QuestionsData.subjects.first['slug'] as String
        : null;
    setState(() => _subject = QuestionsData.bankFor(_slug!));
  }

  void _pickSubject(String slug) {
    setState(() {
      _slug = slug;
      _topic = null;
      _subject = QuestionsData.bankFor(slug);
    });
  }

  @override
  Widget build(BuildContext context) {
    final subjects = QuestionsData.subjects;

    if (_subject == null) {
      return Scaffold(
        appBar: AppBar(title: const Text('Topic Drill')),
        body: const Center(child: CircularProgressIndicator()),
      );
    }

    final weak = _slug != null ? Store.topicStats(_slug!) : <Map<String, dynamic>>[];
    final pool = _topic == null
        ? _subject!.questions
        : _subject!.questionsForTopic(_topic!);
    final session = pool.length > _count ? pool.sublist(0, _count) : pool;

    return Scaffold(
      appBar: AppBar(
        title: const Text('Topic Drill'),
        actions: [
          PopupMenuButton<String>(
            onSelected: _pickSubject,
            itemBuilder: (_) => [
              for (final s in subjects)
                PopupMenuItem(
                    value: s['slug'] as String,
                    child: Text(s['display'] as String)),
            ],
            child: Padding(
              padding: const EdgeInsets.only(right: 12),
              child: Text(
                _subject!.display,
                style: const TextStyle(color: Colors.white, fontSize: 14),
              ),
            ),
          ),
        ],
      ),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          // Subject + topic selectors
          DropdownButtonFormField<String>(
            key: ValueKey(_slug),
            initialValue: _topic,
            isExpanded: true,
            decoration: const InputDecoration(
              labelText: 'Topic',
              border: OutlineInputBorder(),
            ),
            items: [
              const DropdownMenuItem(value: null, child: Text('All topics')),
              for (final t in _subject!.topics)
                DropdownMenuItem(
                    value: t['name'] as String,
                    child: Text(
                        '${t['name']} (${t['n']})',
                        overflow: TextOverflow.ellipsis)),
            ],
            onChanged: (v) => setState(() => _topic = v),
          ),
          const SizedBox(height: 12),
          // Count segments
          Row(
            children: [
              for (final n in _counts)
                Padding(
                  padding: const EdgeInsets.only(right: 6),
                  child: Material(
                    color: n == _count ? const Color(0xFF0D9488) : Colors.white,
                    borderRadius: BorderRadius.circular(8),
                    child: InkWell(
                      borderRadius: BorderRadius.circular(8),
                      onTap: () => setState(() => _count = n),
                      child: Padding(
                        padding: const EdgeInsets.symmetric(
                            horizontal: 12, vertical: 6),
                        child: Text('$n',
                            style: TextStyle(
                                color: n == _count ? Colors.white : Colors.black87,
                                fontSize: 13,
                                fontWeight: n == _count ? FontWeight.bold : null)),
                      ),
                    ),
                  ),
                ),
            ],
          ),
          const SizedBox(height: 12),
          // Weakest topic hint
          if (weak.isNotEmpty)
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: const Color(0xFFe4572e).withValues(alpha: 0.08),
                borderRadius: BorderRadius.circular(10),
                border: Border.all(
                    color: const Color(0xFFe4572e).withValues(alpha: 0.4)),
              ),
              child: Row(
                children: [
                  Expanded(
                    child: Text(
                      'Weakest topic: ${weak.first['topic']} (${weak.first['pct']}% of ${weak.first['total']} answered)',
                      style: const TextStyle(fontSize: 13),
                    ),
                  ),
                  if (weak.first['topic'] != _topic)
                    TextButton(
                      onPressed: () => setState(() => _topic = weak.first['topic'] as String),
                      child: const Text('Drill it',
                          style:
                              TextStyle(color: Color(0xFFe4572e), fontSize: 13)),
                    ),
                ],
              ),
            ),
          const SizedBox(height: 16),
          // Topic progress bars
          if (_slug != null && weak.isNotEmpty) ...[
            const Text('Topic mastery',
                style:
                    TextStyle(fontWeight: FontWeight.w600, fontSize: 14)),
            const SizedBox(height: 8),
            for (final t in _subject!.topics)
              _MasteryBar(
                  name: t['name'] as String,
                  row: weak.firstWhere(
                      (w) => w['topic'] == t['name'],
                      orElse: () => const {'topic': '', 'pct': 0})),
            const SizedBox(height: 16),
          ],
          // Question stream
          ...session.map((q) => QuestionCard(
                q: q,
                subjectSlug: _slug,
                onAnswer: (i) => Store.recordAnswer(
                  _slug!,
                  q.id.toString(),
                  q.topic,
                  i == q.correctIndex,
                ),
              )),
        ],
      ),
    );
  }
}

class _MasteryBar extends StatelessWidget {
  final String name;
  final Map<String, dynamic> row;
  const _MasteryBar({required this.name, required this.row});

  @override
  Widget build(BuildContext context) {
    final int pct = (row['pct'] as int? ?? 0);
    final Color color = pct >= 80
        ? const Color(0xFF14B8A6)
        : pct >= 50
            ? const Color(0xFFf5a623)
            : const Color(0xFFe4572e);
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 4),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Expanded(child: Text(name, style: const TextStyle(fontSize: 12))),
              Text('$pct%',
                  style: TextStyle(
                      fontSize: 12,
                      color: color,
                      fontWeight: FontWeight.bold)),
            ],
          ),
          const SizedBox(height: 3),
          ClipRRect(
            borderRadius: BorderRadius.circular(4),
            child: LinearProgressIndicator(
              value: pct / 100,
              backgroundColor: Colors.grey.shade200,
              color: color,
              minHeight: 6,
            ),
          ),
        ],
      ),
    );
  }
}
