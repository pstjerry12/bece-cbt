import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';

/// Progress store mirroring the React app's localStorage store.
/// State is persisted as a single JSON blob in SharedPreferences.
class Store {
  Store._();

  static SharedPreferences? _prefs;
  static const _key = 'examready_junior_waec_v1';

  static Map<String, dynamic> _state = _empty();

  static Map<String, dynamic> _empty() {
    return {
      'attempts': <String, dynamic>{},
      'quizzes': 0,
      'questionsAsked': 0,
      'studyMin': 0,
      'attemptsCount': <String, dynamic>{},
      'lastDay': null,
      'streak': 0,
      'bestMock': null,
      'missed': <String, dynamic>{},
      'satisfied': <String, dynamic>{},
      'mastered': <String, dynamic>{},
      'mockHistory': <dynamic>[],
    };
  }

  static Future init(SharedPreferences prefs) async {
    _prefs = prefs;
    final String? saved = prefs.getString(_key);
    if (saved != null) {
      try {
        _state = jsonDecode(saved) as Map<String, dynamic>;
      } catch (_) {
        _state = _empty();
      }
    }
    _state.putIfAbsent('mockHistory', () => <dynamic>[]);
  }

  static Map<String, dynamic> get state => _state;

  static Future<void> save() async {
    if (_prefs == null) return;
    await _prefs!.setString(_key, jsonEncode(_state));
  }

  // --- convenience getters ---
  static int get quizzes => _state['quizzes'] as int? ?? 0;
  static int get questionsAsked => _state['questionsAsked'] as int? ?? 0;
  static int get streak => _state['streak'] as int? ?? 0;
  static double get studyMin => (_state['studyMin'] as num? ?? 0).toDouble();
  static List<Map<String, dynamic>> get mockHistory {
    return List<Map<String, dynamic>>.from(
      _state['mockHistory'] as List<dynamic>? ?? const <dynamic>[],
    );
  }

  // --- streak helper (shared) ---
  static void _bumpStreak() {
    final String today = DateTime.now().toIso8601String().substring(0, 10);
    final String? lastDay = _state['lastDay'] as String?;
    if (lastDay == today) {
      return; // already counted today
    }
    final String twoDaysAgo =
        DateTime.now().subtract(const Duration(days: 2)).toIso8601String().substring(0, 10);
    _state['streak'] = (lastDay == twoDaysAgo ? (streak) : 0) + 1;
    _state['lastDay'] = today;
  }

  /// Record a single answered question (Learn mode / Topic Drill).
  static void recordAnswer(
    String subject,
    String questionId,
    String topic,
    bool correct,
  ) {
    _bumpStreak();
    _state['questionsAsked'] = (questionsAsked) + 1;
    _state['studyMin'] = studyMin + 0.25;

    final Map<String, dynamic> attempts =
        _state['attempts'] as Map<String, dynamic>;
    final Map<String, dynamic> att =
        (attempts[subject] as Map<String, dynamic>?) ??
            {'total': 0, 'correct': 0, 'byTopic': <String, dynamic>{}};
    att['total'] = (att['total'] as int? ?? 0) + 1;
    if (correct) att['correct'] = (att['correct'] as int? ?? 0) + 1;

    final Map<String, dynamic> byTopic =
        att['byTopic'] as Map<String, dynamic>;
    final Map<String, dynamic> tEntry =
        (byTopic[topic] as Map<String, dynamic>?) ?? {'t': 0, 'c': 0};
    tEntry['t'] = (tEntry['t'] as int? ?? 0) + 1;
    if (correct) tEntry['c'] = (tEntry['c'] as int? ?? 0) + 1;
    byTopic[topic] = tEntry;
    att['byTopic'] = byTopic;
    attempts[subject] = att;
    _state['attempts'] = attempts;

    // mastered / missed lists
    if (correct) {
      final List<dynamic> mastered =
          ((_state['mastered'] as Map<String, dynamic>)[subject]
                  as List<dynamic>?) ??
              <dynamic>[];
      if (!mastered.contains(questionId)) mastered.add(questionId);
      (_state['mastered'] as Map<String, dynamic>)[subject] = mastered;
      final List<dynamic> missed =
          ((_state['missed'] as Map<String, dynamic>)[subject]
                  as List<dynamic>?) ??
              <dynamic>[];
      (_state['missed'] as Map<String, dynamic>)[subject] =
          missed.where((id) => id != questionId).toList();
    } else {
      final List<dynamic> missed =
          ((_state['missed'] as Map<String, dynamic>)[subject]
                  as List<dynamic>?) ??
              <dynamic>[];
      if (!missed.contains(questionId)) missed.add(questionId);
      (_state['missed'] as Map<String, dynamic>)[subject] = missed;
      final List<dynamic> mastered =
          ((_state['mastered'] as Map<String, dynamic>)[subject]
                  as List<dynamic>?) ??
              <dynamic>[];
      (_state['mastered'] as Map<String, dynamic>)[subject] =
          mastered.where((id) => id != questionId).toList();
    }
    save();
  }

  /// Record a finished timed mock (increments quizzes once, not per question).
  static void recordMockResult(
    double scorePct,
    List<Map<String, dynamic>> perSubject,
  ) {
    _bumpStreak();
    final Map<String, dynamic> best = {
      'scorePct': scorePct,
      'date': DateTime.now().toIso8601String(),
      'perSubject': perSubject,
    };
    _state['bestMock'] = best;
    _state['quizzes'] = (quizzes) + 1;

    final List<dynamic> history =
        List<dynamic>.from(_state['mockHistory'] as List<dynamic>? ?? []);
    history.add({'scorePct': scorePct, 'date': best['date']});
    if (history.length > 20) {
      history.removeRange(0, history.length - 20);
    }
    _state['mockHistory'] = history;
    save();
  }

  /// Per-topic stats for one subject: [{topic,total,correct,pct}] ascending.
  static List<Map<String, dynamic>> topicStats(String subject) {
    final Map<String, dynamic>? att =
        (_state['attempts'] as Map<String, dynamic>)[subject]
            as Map<String, dynamic>?;
    final Map<String, dynamic> byTopic =
        (att?['byTopic'] as Map<String, dynamic>?) ?? <String, dynamic>{};
    final List<Map<String, dynamic>> rows = byTopic.entries.map((e) {
      final Map<String, dynamic> v =
          Map<String, dynamic>.from(e.value as Map<dynamic, dynamic>);
      final int t = v['t'] as int? ?? 0;
      final int c = v['c'] as int? ?? 0;
      return {
        'topic': e.key,
        'total': t,
        'correct': c,
        'pct': t > 0 ? ((c / t) * 100).round() : 0,
      };
    }).toList()
      ..sort((a, b) => (a['pct'] as int).compareTo(b['pct'] as int));
    return rows;
  }

  /// Overall % for one subject (0 if no attempts).
  static double subjectScore(String subject) {
    final Map<String, dynamic>? att =
        (_state['attempts'] as Map<String, dynamic>)[subject]
            as Map<String, dynamic>?;
    final int total = att?['total'] as int? ?? 0;
    final int correct = att?['correct'] as int? ?? 0;
    return total > 0 ? ((correct / total) * 100).roundToDouble() : 0.0;
  }

  /// Satisfaction (👍/👎) per question.
  static void setSatisfaction(String subject, String questionId, bool up) {
    final Map<String, dynamic> sat =
        _state['satisfied'] as Map<String, dynamic>;
    final Map<String, dynamic> s =
        (sat[subject] as Map<String, dynamic>?) ?? {'up': <dynamic>[], 'down': <dynamic>[]};
    s['up'] = List<dynamic>.from(s['up'] as List<dynamic>? ?? [])
        .where((id) => id != questionId)
        .toList();
    s['down'] = List<dynamic>.from(s['down'] as List<dynamic>? ?? [])
        .where((id) => id != questionId)
        .toList();
    (up ? s['up'] : s['down']).add(questionId);
    sat[subject] = s;
    _state['satisfied'] = sat;
    save();
  }

  /// Returns 'up', 'down' or null.
  static String? getSatisfaction(String subject, String questionId) {
    final Map<String, dynamic>? s =
        (_state['satisfied'] as Map<String, dynamic>)[subject]
            as Map<String, dynamic>?;
    if (s == null) return null;
    if ((s['up'] as List<dynamic>? ?? []).contains(questionId)) return 'up';
    if ((s['down'] as List<dynamic>? ?? []).contains(questionId)) {
      return 'down';
    }
    return null;
  }

  static Future<void> resetAll() async {
    _state = _empty();
    await save();
  }
}
