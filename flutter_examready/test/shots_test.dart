import 'package:examready_junior_waec/data/questions_data.dart';
import 'package:examready_junior_waec/main.dart';
import 'package:examready_junior_waec/store/store.dart';
import 'package:examready_junior_waec/widgets/question_view.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  testWidgets('shots', (tester) async {
    tester.view.physicalSize = const Size(720, 1520);
    tester.view.devicePixelRatio = 2;
    SharedPreferences.setMockInitialValues({});
    await Store.init(await SharedPreferences.getInstance());
    await tester.runAsync(() async {
      for (final f in ['Inter', 'Poppins']) {
        final l = FontLoader(f);
        for (final w in ['400Regular', '600SemiBold', '700Bold', '800ExtraBold']) {
          l.addFont(rootBundle.load('assets/fonts/${f}_$w.ttf'));
        }
        await l.load();
      }
      await (FontLoader('MaterialIcons')..addFont(rootBundle.load('fonts/MaterialIcons-Regular.otf'))).load();
      await QuestionsData.loadAll();
    });
    Future<void> shot(String n) =>
        expectLater(find.byType(ExamReadyApp), matchesGoldenFile('shots/$n.png'));
    Future<void> tap(Finder f) async {
      await tester.ensureVisible(f);
      await tester.pump(const Duration(milliseconds: 400));
      await tester.tap(f);
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));
    }
    final b = find.descendant(of: find.byType(QuestionView), matching: find.text('B'));

    await tester.pumpWidget(const ExamReadyApp());
    await tester.pumpAndSettle();
    await shot('1');
    await tap(find.text('Practise'));
    await tap(find.text('Start practice'));
    await tap(b);
    await shot('2');
    await tester.pageBack();
    await tester.pumpAndSettle();
    await tap(find.text('Mock exam'));
    for (final n in ['Computer Studies', 'English Language', 'Mathematics', 'Igbo Language']) {
      await tester.scrollUntilVisible(find.text(n), 100);
      await tap(find.text(n));
    }
    await shot('3');
    await tap(find.text('Start mock exam'));
    await tap(b);
    await shot('4');
    await tap(find.text('Submit'));
    await tap(find.text('Yes, submit'));
    await shot('5');
    await tap(find.text('Back home'));
    await tap(find.textContaining('Official sources'));
    await shot('6');
  });
}
