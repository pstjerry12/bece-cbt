import 'dart:math';

import 'package:material_ui/material_ui.dart';
import 'package:examready_junior_waec/data/questions_data.dart';
import 'package:examready_junior_waec/models/question_model.dart';
import 'package:examready_junior_waec/store/store.dart';
import 'package:examready_junior_waec/widgets/question_card.dart';

class LearnScreen extends StatefulWidget {
  const LearnScreen({super.key});

  @override
  State<LearnScreen> createState() => _LearnScreenState();
}

class _LearnScreenState extends State<LearnScreen> {
  static const _sizes = [10, 20, 50];

  String? _slug;
  int _size = 20;
  int _seed = 0;
  SubjectBank? _subject;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    await QuestionsData.loadAll();
    if (!mounted) return;
    _slug ??= QuestionsData.subjects.isNotEmpty
        ? QuestionsData.subjects.first['slug'] as String
        : null;
    setState(() {
      _subject = QuestionsData.bankFor(_slug!);
    });
  }

  List<Question> _session() {
    if (_subject == null) return [];
    final pool = List<Question>.from(_subject!.questions);
    final rand = Random(_seed * 7919 + _slug!.length * 31);
    pool.shuffle(rand);
    return pool.length > _size ? pool.sublist(0, _size) : pool;
  }

  @override
  Widget build(BuildContext context) {
    final subjects = QuestionsData.subjects;

    if (_subject == null) {
      return Scaffold(
        appBar: AppBar(title: const Text('Learn Mode')),
        body: const Center(child: CircularProgressIndicator()),
      );
    }

    return Scaffold(
      appBar: AppBar(
        title: const Text('Learn Mode'),
        actions: [
          // Subject picker
          PopupMenuButton<String>(
            onSelected: (slug) {
              setState(() {
                _slug = slug;
                _subject = QuestionsData.bankFor(slug);
                _seed = 0;
              });
            },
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
          // Session controls
          Row(
            children: [
              for (final n in _sizes)
                segmentButton(n, n == _size, () => setState(() => _size = n)),
              const Spacer(),
              TextButton.icon(
                onPressed: () => setState(() => _seed++),
                icon: const Icon(Icons.shuffle, size: 18),
                label: const Text('Shuffle'),
              ),
            ],
          ),
          const SizedBox(height: 12),
          // Question stream
          ..._session()
              .map((q) => QuestionCard(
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

  Widget segmentButton(int n, bool on, VoidCallback tap) {
    return Padding(
      padding: const EdgeInsets.only(right: 6),
      child: Material(
        color: on ? const Color(0xFF0D9488) : Colors.transparent,
        borderRadius: BorderRadius.circular(8),
        child: InkWell(
          borderRadius: BorderRadius.circular(8),
          onTap: tap,
          child: Padding(
            padding:
                const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
            child: Text('$n Qs',
                style: TextStyle(
                    color: on ? Colors.white : Colors.black87,
                    fontSize: 13,
                    fontWeight: on ? FontWeight.bold : null)),
          ),
        ),
      ),
    );
  }
}
