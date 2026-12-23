import 'package:material_ui/material_ui.dart';

/// In-app privacy policy, matching https://bece-cbt.vercel.app/privacy.html
class PrivacyScreen extends StatelessWidget {
  const PrivacyScreen({super.key});

  static const String url = 'https://bece-cbt.vercel.app/privacy.html';

  @override
  Widget build(BuildContext context) {
    const heading = TextStyle(fontSize: 17, fontWeight: FontWeight.bold);
    Widget section(String title, String body) => Padding(
          padding: const EdgeInsets.only(bottom: 16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(title, style: heading),
              const SizedBox(height: 4),
              Text(body, style: const TextStyle(fontSize: 15, height: 1.4)),
            ],
          ),
        );
    return Scaffold(
      appBar: AppBar(title: const Text('Privacy policy')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              'Published by Nexus Digital Collective Ltd\n'
              'Contact: nexusdigitalcollectiveltd@gmail.com\n'
              'Last updated: 21 December 2026',
              style: TextStyle(fontSize: 14, height: 1.4),
            ),
            const SizedBox(height: 16),
            section('Information we collect',
                'We do not collect your name, email address, phone number, location, photos, contacts or any other personal information. The app has no account or login.'),
            section('Information stored on your device',
                'Your scores, answers, missed questions, streak and settings are saved only on this phone. We cannot see them and they are not sent to us or anyone else. Clearing the app data or uninstalling the app deletes them.'),
            section('Sharing of information',
                'We do not sell, share or transfer any personal information to third parties.'),
            section('Internet use',
                'All questions are inside the app, so it works without internet. The official source links on the About page open in your phone\'s browser; those websites have their own privacy policies.'),
            section('Children',
                'The app is meant for JSS3 students, usually aged 13 and above. We do not knowingly collect personal information from anyone.'),
            section('Changes to this policy',
                'If we add features such as advertising or paid subscriptions, we will update this policy before they are released.'),
            const Text('Full policy online:', style: heading),
            const SizedBox(height: 4),
            const SelectableText(url, style: TextStyle(fontSize: 15, color: Color(0xFF12355B))),
          ],
        ),
      ),
    );
  }
}
