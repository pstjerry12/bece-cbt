import 'package:examready_junior_waec/main.dart';
import 'package:examready_junior_waec/store/store.dart' as store;
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  testWidgets('App boots and shows the home hero', (tester) async {
    SharedPreferences.setMockInitialValues({});
    await store.Store.init(await SharedPreferences.getInstance());

    await tester.pumpWidget(const ExamReadyApp());
    expect(find.text('PASS YOUR BECE'), findsOneWidget);
  });
}
