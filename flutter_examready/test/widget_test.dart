import 'dart:math';

import 'package:examready_junior_waec/data/questions_data.dart';
import 'package:examready_junior_waec/main.dart';
import 'package:examready_junior_waec/screens/about_screen.dart';
import 'package:examready_junior_waec/screens/exam_screen.dart';
import 'package:examready_junior_waec/store/store.dart';
import 'package:examready_junior_waec/theme.dart';
import 'package:examready_junior_waec/widgets/question_view.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  Future<void> boot(WidgetTester tester) async {
    // A small phone: 360 x 720.
    tester.view.physicalSize = const Size(720, 1440);
    tester.view.devicePixelRatio = 2;
    addTearDown(tester.view.reset);
    SharedPreferences.setMockInitialValues({});
    await Store.init(await SharedPreferences.getInstance());
    await Store.resetAll();
    await tester.runAsync(QuestionsData.loadAll);
  }

  Future<void> tap(WidgetTester tester, Finder f) async {
    await tester.ensureVisible(f);
    await tester.pumpAndSettle();
    await tester.tap(f);
    await tester.pumpAndSettle();
  }

  testWidgets('Home shows the new design', (tester) async {
    await boot(tester);
    await tester.pumpWidget(const ExamReadyApp());
    await tester.pumpAndSettle();
    expect(find.text('What do you want to do today?'), findsOneWidget);
    expect(find.text('Mathematics'), findsOneWidget);
    expect(find.text('Mock exam'), findsOneWidget);
  });

  testWidgets('About lists the official government sources', (tester) async {
    await boot(tester);
    await tester.pumpWidget(MaterialApp(theme: appTheme(), home: const AboutScreen()));
    for (final s in officialSources) {
      await tester.scrollUntilVisible(find.text(s.url), 200);
      expect(find.text(s.url), findsOneWidget);
    }
  });

  testWidgets('Practise explains the answer', (tester) async {
    await boot(tester);
    await tester.pumpWidget(const ExamReadyApp());
    await tester.pumpAndSettle();
    await tap(tester, find.text('Practise'));
    await tap(tester, find.text('Start practice'));
    await tap(tester, find.descendant(of: find.byType(QuestionView), matching: find.text('A')));
    expect(find.textContaining(RegExp('Correct|Not quite')), findsWidgets);
    expect(Store.questionsAsked, 1);
  });

  testWidgets('Mock exam accepts answers and gives a result', (tester) async {
    await boot(tester);
    await tester.pumpWidget(MaterialApp(theme: appTheme(), home: const ExamScreen()));
    for (final name in ['Computer Studies', 'English Language', 'Mathematics', 'Igbo Language']) {
      await tester.scrollUntilVisible(find.text(name), 100);
      await tap(tester, find.text(name));
    }
    // The paper has a running timer, so pump instead of settling.
    await tester.tap(find.text('Start mock exam'));
    await tester.pump();
    final option = find.descendant(of: find.byType(QuestionView), matching: find.text('B'));
    await tester.ensureVisible(option);
    await tester.pump();
    await tester.tap(option);
    await tester.pump();

    await tester.tap(find.text('Submit'));
    await tester.pump(const Duration(milliseconds: 500));
    expect(find.textContaining('You answered 1 of 60'), findsOneWidget);
    await tester.tap(find.text('Yes, submit'));
    await tester.pumpAndSettle();
    expect(find.text('Mock exam complete'), findsOneWidget);
    expect(Store.quizzes, 1);
    expect(Store.questionsAsked, 1);
  });

  test('Mock mix is 10 Easy, 3 Medium, 2 Hard', () async {
    TestWidgetsFlutterBinding.ensureInitialized();
    await QuestionsData.loadAll();
    for (final s in QuestionsData.subjects) {
      final picked = mockQuestions(QuestionsData.bankFor(s['slug'] as String)!.questions, Random(1));
      int of(String d) => picked.where((q) => q.difficulty == d).length;
      expect([of('Easy'), of('Medium'), of('Hard')], [10, 3, 2], reason: s['slug'] as String);
    }
  });
}
