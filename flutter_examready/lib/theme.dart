import 'package:material_ui/material_ui.dart';

/// ExamReady colours: navy and gold.
class C {
  static const navy = Color(0xFF12355B);
  static const gold = Color(0xFFE3B111);
  static const bg = Color(0xFFF4F6FA);
  static const ink = Color(0xFF12233A);
  static const muted = Color(0xFF5A6B82);
  static const line = Color(0xFFDCE3EC);
  static const edge = Color(0xFFC3CDDA);
  static const tint = Color(0xFFEAF0F7);
  static const onNavy = Color(0xFFC9D6E6);
  static const green = Color(0xFF1F7A4D);
  static const greenBg = Color(0xFFE7F4EC);
  static const red = Color(0xFFB3261E);
  static const redBg = Color(0xFFFDECEA);
  static const amber = Color(0xFFB7860B);
  static const note = Color(0xFFFFF4D6);
}

const headingFont = 'Poppins';

TextStyle heading(double size, {Color color = C.ink, FontWeight weight = FontWeight.w700}) =>
    TextStyle(fontFamily: headingFont, fontSize: size, height: 1.3, fontWeight: weight, color: color);

ThemeData appTheme() {
  final scheme = ColorScheme.fromSeed(seedColor: C.navy).copyWith(
    primary: C.navy,
    onPrimary: Colors.white,
    surface: Colors.white,
    onSurface: C.ink,
  );
  return ThemeData(
    useMaterial3: true,
    fontFamily: 'Inter',
    colorScheme: scheme,
    scaffoldBackgroundColor: C.bg,
    appBarTheme: const AppBarTheme(
      backgroundColor: Colors.white,
      foregroundColor: C.navy,
      elevation: 0,
      scrolledUnderElevation: 1,
    ),
  );
}

/// Grade bands matching the web app (input: 0–100).
({String grade, String label, String note}) gradeFor(double pct) {
  if (pct >= 90) return (grade: 'A', label: 'Excellent', note: 'Distinction level');
  if (pct >= 80) return (grade: 'B', label: 'Very Good', note: 'High credit');
  if (pct >= 70) return (grade: 'C', label: 'Good', note: 'Solid credit');
  if (pct >= 60) return (grade: 'D', label: 'Credit', note: 'Above pass mark');
  if (pct >= 50) return (grade: 'E', label: 'Pass', note: 'Above the 50% pass line');
  if (pct >= 40) {
    return (grade: 'F5–F6', label: 'Marginal', note: 'Below pass, keep practising weak topics');
  }
  return (grade: 'F7', label: 'Fail', note: 'Below 40%, use Practise to rebuild the basics');
}
