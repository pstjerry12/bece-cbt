import 'package:material_ui/material_ui.dart';
import 'package:examready_junior_waec/theme.dart';

/// Scrolling page with an optional button area fixed at the bottom.
class AppPage extends StatelessWidget {
  final String? title;
  final List<Widget> children;
  final Widget? footer;
  const AppPage({super.key, this.title, required this.children, this.footer});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: title == null ? null : Text(title!, style: heading(20))),
      body: SafeArea(
        top: false,
        child: Column(
          children: [
            Expanded(
              child: ListView(padding: const EdgeInsets.fromLTRB(16, 18, 16, 16), children: children),
            ),
            if (footer != null) Padding(padding: const EdgeInsets.fromLTRB(16, 8, 16, 16), child: footer),
          ],
        ),
      ),
    );
  }
}

class Label extends StatelessWidget {
  final String text;
  const Label(this.text, {super.key});

  @override
  Widget build(BuildContext context) => Padding(
        padding: const EdgeInsets.only(top: 16, bottom: 10),
        child: Text(text,
            style: const TextStyle(fontSize: 15, fontWeight: FontWeight.w700, color: Color(0xFF3A4A60))),
      );
}

/// Main action button. [outlined] gives the white version with a navy border.
class AppButton extends StatelessWidget {
  final String label;
  final VoidCallback? onTap;
  final bool outlined;
  final Color color;
  final Color textColor;
  const AppButton(this.label,
      {super.key, this.onTap, this.outlined = false, this.color = C.navy, this.textColor = Colors.white});

  @override
  Widget build(BuildContext context) {
    final disabled = onTap == null;
    return Material(
      color: disabled ? C.edge : (outlined ? Colors.white : color),
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(14),
        side: outlined && !disabled ? const BorderSide(color: C.navy, width: 2) : BorderSide.none,
      ),
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: onTap,
        child: Container(
          constraints: const BoxConstraints(minHeight: 56),
          width: double.infinity,
          alignment: Alignment.center,
          padding: const EdgeInsets.symmetric(horizontal: 12),
          child: Text(label,
              textAlign: TextAlign.center,
              style: TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.w700,
                  color: disabled ? const Color(0xFF4A5A70) : (outlined ? C.navy : textColor))),
        ),
      ),
    );
  }
}

/// Large dropdown that opens a list from the bottom of the screen.
class Picker<T> extends StatelessWidget {
  final T value;
  final List<T> items;
  final String Function(T) label;
  final String? Function(T)? detail;
  final String? caption;
  final ValueChanged<T> onPick;
  const Picker({
    super.key,
    required this.value,
    required this.items,
    required this.label,
    required this.onPick,
    this.detail,
    this.caption,
  });

  Future<void> _open(BuildContext context) async {
    final picked = await showModalBottomSheet<int>(
      context: context,
      showDragHandle: true,
      backgroundColor: Colors.white,
      builder: (context) => SafeArea(
        child: ListView(
          shrinkWrap: true,
          children: [
            for (int i = 0; i < items.length; i++)
              ListTile(
                selected: items[i] == value,
                selectedTileColor: C.tint,
                title: Text(label(items[i]),
                    style: TextStyle(fontWeight: items[i] == value ? FontWeight.w700 : FontWeight.w400)),
                trailing: detail == null
                    ? null
                    : Text(detail!(items[i]) ?? '', style: const TextStyle(color: C.muted, fontSize: 13)),
                onTap: () => Navigator.pop(context, i),
              ),
          ],
        ),
      ),
    );
    if (picked != null) onPick(items[picked]);
  }

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Colors.white,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(14),
        side: const BorderSide(color: C.navy, width: 2),
      ),
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: () => _open(context),
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
          child: Row(
            children: [
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    if (caption != null)
                      Text(caption!,
                          style: const TextStyle(fontSize: 12, color: C.muted, fontWeight: FontWeight.w600)),
                    Text(label(value), style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w700)),
                  ],
                ),
              ),
              const Icon(Icons.arrow_drop_down, color: C.ink),
            ],
          ),
        ),
      ),
    );
  }
}
