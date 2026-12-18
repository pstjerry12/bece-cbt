import 'dart:convert';

import 'package:flutter/services.dart' show rootBundle;
import 'package:examready_junior_waec/models/question_model.dart';

/// Loads the 10 subject banks from assets/data/*.json.
///
/// index.json holds the subject list (slug/display/count/topics).
/// Each subject file holds that subject's 1000 questions.
class QuestionsData {
  QuestionsData._();

  static Map<String, SubjectBank>? _banks;
  static List<Map<String, dynamic>> _index = const [];

  /// Load index + all subject banks (10 files, each 1000 questions).
  static Future<void> loadAll() async {
    if (_banks != null) return;
    final String indexJson =
        await rootBundle.loadString('assets/data/index.json');
    final Map<String, dynamic> indexMap =
        jsonDecode(indexJson) as Map<String, dynamic>;
    _index =
        List<Map<String, dynamic>>.from(indexMap['subjects'] as List<dynamic>);

    final banks = <String, SubjectBank>{};
    for (final s in _index) {
      final String slug = s['slug'] as String;
      final String fileJson =
          await rootBundle.loadString('assets/data/$slug.json');
      final Map<String, dynamic> fileMap =
          jsonDecode(fileJson) as Map<String, dynamic>;
      banks[slug] =
          SubjectBank.fromJson(slug, fileMap);
    }
    _banks = banks;
  }

  /// Subjects from index.json (10 rows).
  static List<Map<String, dynamic>> get subjects => _index;

  /// A subject's bank (call [loadAll] first).
  static SubjectBank? bankFor(String slug) => _banks?[slug];

  /// All questions across all subjects.
  static int get totalCount =>
      _banks?.values.fold<int>(0, (sum, b) => sum + b.questions.length) ?? 0;
}
