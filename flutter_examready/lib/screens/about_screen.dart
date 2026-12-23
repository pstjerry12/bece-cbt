import 'package:material_ui/material_ui.dart';
import 'package:url_launcher/url_launcher.dart';
import 'package:examready_junior_waec/theme.dart';
import 'package:examready_junior_waec/widgets/common.dart';
import 'privacy_screen.dart';

const disclaimer =
    'ExamReady is an independent practice app published by Nexus Digital Collective Ltd. '
    'It does not represent any government or examination body, and is not affiliated with or '
    'endorsed by NECO, WAEC, NERDC or any Ministry of Education.';

/// Official places to check government exam and curriculum information.
const officialSources = [
  (
    title: 'BECE (Junior WAEC) information, NECO',
    url: 'https://neco.gov.ng/exams/bece',
  ),
  (
    title: 'BECE result checking, NECO',
    url: 'https://results.neco.gov.ng',
  ),
  (
    title: 'Basic Education curriculum, NERDC',
    url: 'https://nerdc.gov.ng',
  ),
];

class AboutScreen extends StatelessWidget {
  const AboutScreen({super.key});

  Future<void> _open(BuildContext context, String url) async {
    final messenger = ScaffoldMessenger.of(context);
    bool ok = false;
    try {
      ok = await launchUrl(Uri.parse(url), mode: LaunchMode.externalApplication);
    } catch (_) {
      ok = false;
    }
    if (!ok) {
      messenger.showSnackBar(SnackBar(content: Text('Could not open the browser. Visit $url')));
    }
  }

  @override
  Widget build(BuildContext context) {
    return AppPage(
      title: 'About',
      children: [
        const Text(disclaimer, style: TextStyle(fontSize: 15, height: 1.5)),
        const Label('Official sources'),
        const Text(
          'Exam dates, registration, subjects and results are decided by the official bodies. '
          'Check them here. The questions in this app are our own practice questions, not past or official exam papers.',
          style: TextStyle(fontSize: 15, height: 1.5),
        ),
        const SizedBox(height: 12),
        for (final s in officialSources)
          Card(
            color: Colors.white,
            child: ListTile(
              title: Text(s.title, style: const TextStyle(fontWeight: FontWeight.w600)),
              subtitle: Text(s.url, style: const TextStyle(color: C.navy, decoration: TextDecoration.underline)),
              trailing: const Icon(Icons.open_in_new, size: 18),
              onTap: () => _open(context, s.url),
            ),
          ),
        const SizedBox(height: 16),
        AppButton('Privacy policy',
            outlined: true,
            onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const PrivacyScreen()))),
      ],
    );
  }
}
