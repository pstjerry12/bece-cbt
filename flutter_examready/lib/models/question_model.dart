class Question {
  final int id;
  final String topic;
  final String q;
  final List<String> options;
  final String answer; // 'A'|'B'|'C'|'D'
  final String explanation;
  final String difficulty; // Easy/Medium/Hard

  Question({
    required this.id,
    required this.topic,
    required this.q,
    required this.options,
    required this.answer,
    required this.explanation,
    required this.difficulty,
  });

  factory Question.fromJson(Map<String, dynamic> json) {
    return Question(
      id: json['id'] as int? ?? 0,
      topic: json['topic'] as String? ?? '',
      q: json['q'] as String? ?? '',
      options: List<String>.from(json['options'] as List? ?? const <dynamic>[]),
      answer: json['answer'] as String? ?? 'A',
      explanation: json['explanation'] as String? ?? '',
      difficulty: json['difficulty'] as String? ?? 'Easy',
    );
  }

  int get correctIndex => answer.codeUnitAt(0) - 65; // A=0

  String getOptionLetter(int i) => ['A', 'B', 'C', 'D'][i];
}

class SubjectBank {
  final String slug;
  final String display;
  final String subject;
  final List<Map<String, dynamic>> topics;
  final List<Question> questions;

  SubjectBank({
    required this.slug,
    required this.display,
    required this.subject,
    required this.topics,
    required this.questions,
  });

  factory SubjectBank.fromJson(String slug, Map<String, dynamic> json) {
    return SubjectBank(
      slug: slug,
      display: json['display'] as String? ?? json['subject'] as String? ?? slug,
      subject: json['subject'] as String? ?? slug,
      topics: List<Map<String, dynamic>>.from(
        json['topics'] as List<dynamic>? ?? const [],
      ),
      questions: (json['questions'] as List<dynamic>? ?? const [])
          .map((e) => Question.fromJson(Map<String, dynamic>.from(e as Map)))
          .toList(),
    );
  }

  List<Question> questionsForTopic(String topicName) =>
      questions.where((q) => q.topic == topicName).toList();
}
