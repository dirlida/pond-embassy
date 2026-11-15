import 'package:flutter/material.dart';

void main() => runApp(const PondApp());

class PondApp extends StatelessWidget {
  const PondApp({super.key});
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'POND',
      theme: ThemeData.dark().copyWith(
        scaffoldBackgroundColor: Colors.black,
        colorScheme: const ColorScheme.dark(primary: Color(0xFF00E5FF)),
      ),
      home: const Home(),
    );
  }
}

class Home extends StatelessWidget {
  const Home({super.key});
  @override
  Widget build(BuildContext context) {
    final seals = [
      ('POND EMBASSY', 'dirlida.github.io/pond-embassy', 'RAW NEVER LAGS'),
      ('POND OS', '32KB Kernel', 'HEAD fbcbad2c5324f560'),
      ('POND LIVE', '2730 LIVE', 'Crystal Attested'),
      ('POND CLOCK', 'TWO-CLOCK', 'WALL MAY LAG'),
    ];
    return Scaffold(
      appBar: AppBar(title: const Text('POND', style: TextStyle(letterSpacing: 4, fontWeight: FontWeight.bold)), centerTitle: true, backgroundColor: Colors.black),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          const Center(child: Text('POND', style: TextStyle(fontSize: 48, fontWeight: FontWeight.w900, letterSpacing: 8))),
          const Center(child: Text('RAW NEVER LAGS  •  WALL MAY LAG', style: TextStyle(color: Colors.cyan))),
          const SizedBox(height: 8),
          const Center(child: Text('Offline • No Chrome • No Server', style: TextStyle(color: Colors.grey))),
          const SizedBox(height: 20),
          for (final s in seals)
            Card(
              color: const Color(0xFF111111),
              child: ListTile(
                leading: const Icon(Icons.verified, color: Colors.cyan),
                title: Text(s.$1, style: const TextStyle(fontWeight: FontWeight.bold)),
                subtitle: Text('${s.$2}\n${s.$3}'),
                isThreeLine: true,
              ),
            ),
          const SizedBox(height: 20),
          const Center(child: Text('POND v1 • Built on GitHub • Runs offline', style: TextStyle(color: Colors.grey))),
        ],
      ),
    );
  }
}
