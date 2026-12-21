import 'package:material_ui/material_ui.dart';
import 'package:examready_junior_waec/data/questions_data.dart';
import 'learn_screen.dart';
import 'exam_screen.dart';
import 'drill_screen.dart';
import 'progress_screen.dart';
import 'privacy_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  @override
  void initState() {
    super.initState();
    // Warm question bank + store
    QuestionsData.loadAll();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('ExamReady: Junior Waec CBT'),
        backgroundColor: Color(0xFF0D9488),
        foregroundColor: Colors.white,
        actions: [
          IconButton(
            icon: const Icon(Icons.privacy_tip_outlined),
            tooltip: 'Privacy policy',
            onPressed: () => Navigator.push(
              context,
              MaterialPageRoute(builder: (_) => const PrivacyScreen()),
            ),
          ),
        ],
      ),
      body: SingleChildScrollView(
        child: Padding(
          padding: const EdgeInsets.all(24.0),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              // Hero badge matching ExamReady screens
              const Row(
                children: [
                  Icon(Icons.emoji_events, color: Color(0xFF0D9488), size: 28),
                  SizedBox(width: 8),
                  Text(
                    'PASS YOUR BECE',
                    style: TextStyle(
                      fontSize: 28,
                      fontWeight: FontWeight.bold,
                      color: Color(0xFF0D9488),
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 16),
              // Tagline
              const Text(
                'Practice Junior WAEC the smart way:',
                style: TextStyle(fontSize: 16, color: Colors.grey),
              ),
              const SizedBox(height: 20),
              // Checklist matching ExamReady promo
              const Text(
                'Features:',
                style: TextStyle(fontSize: 14, fontWeight: FontWeight.w600, color: Color(0xFF0D9488)),
              ),
              const SizedBox(height: 8),
              Wrap(
                spacing: 12,
                runSpacing: 8,
                children: const [
                  _Chip('10,000+ questions'),
                  _Chip('Learn mode with explanations'),
                  _Chip('Timed CBT mocks'),
                  _Chip('Topic Drill'),
                  _Chip('Progress analysis'),
                ],
              ),
              const SizedBox(height: 32),
              // Quick start buttons matching ExamReady format
              const Text(
                'Start Practising:',
                style: TextStyle(fontSize: 14, fontWeight: FontWeight.w600),
              ),
              const SizedBox(height: 12),
              Wrap(
                spacing: 12,
                runSpacing: 12,
                children: [
                  _StartButton(
                    icon: Icons.book,
                    label: 'Learn Mode',
                    onTap: () => Navigator.push(
                      context,
                      MaterialPageRoute(builder: (_) => const LearnScreen()),
                    ),
                    color: Color(0xFF0D9488),
                  ),
                  _StartButton(
                    icon: Icons.timer,
                    label: 'Timed Mock',
                    onTap: () => Navigator.push(
                      context,
                      MaterialPageRoute(builder: (_) => const ExamScreen()),
                    ),
                    color: Color(0xFF0D9488),
                  ),
                  _StartButton(
                    icon: Icons.palette,
                    label: 'Topic Drill',
                    onTap: () => Navigator.push(
                      context,
                      MaterialPageRoute(builder: (_) => const DrillScreen()),
                    ),
                    color: Color(0xFF0D9488),
                  ),
                  _StartButton(
                    icon: Icons.bar_chart,
                    label: 'Progress',
                    onTap: () => Navigator.push(
                      context,
                      MaterialPageRoute(builder: (_) => ProgressScreen()),
                    ),
                    color: Color(0xFF0D9488),
                  ),
                ],
              ),
              const SizedBox(height: 40),
              // Footer note
              const Text(
                'All questions include explanations. Data stored locally — practice offline.',
                style: TextStyle(fontSize: 13, color: Colors.grey),
                textAlign: TextAlign.center,
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _Chip extends StatelessWidget {
  final String label;
  const _Chip(this.label);
  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
      decoration: BoxDecoration(
        color: Color(0xFF0D9488).withValues(alpha: 0.1),
        border: Border.all(color: Color(0xFF0D9488), width: 1),
        borderRadius: BorderRadius.circular(20),
      ),
      child: Text(
        label,
        style: const TextStyle(color: Color(0xFF0D9488), fontSize: 12),
      ),
    );
  }
}

class _StartButton extends StatelessWidget {
  final IconData icon;
  final String label;
  final VoidCallback onTap;
  final Color color;
  const _StartButton({
    required this.icon,
    required this.label,
    required this.onTap,
    required this.color,
  });
  @override
  Widget build(BuildContext context) {
    return Material(
      color: Colors.white,
      borderRadius: BorderRadius.circular(12),
      child: InkWell(
        borderRadius: BorderRadius.circular(12),
        onTap: onTap,
        child: Container(
          padding: const EdgeInsets.all(16),
          child: Row(
            mainAxisSize: MainAxisSize.min,
            children: [
              Icon(icon, color: color, size: 28),
              const SizedBox(width: 12),
              Text(
                label,
                style: TextStyle(
                  fontSize: 16,
                  fontWeight: FontWeight.w600,
                  color: color,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}