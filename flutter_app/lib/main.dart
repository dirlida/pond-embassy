import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;

void main() => runApp(const PondApp());

class PondApp extends StatelessWidget {
  const PondApp({super.key});
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Pond',
      theme: ThemeData.dark().copyWith(scaffoldBackgroundColor: const Color(0xFF0A0A0A)),
      home: const HomePage(),
      debugShowCheckedModeBanner: false,
    );
  }
}

class HomePage extends StatefulWidget {
  const HomePage({super.key});
  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  Map<String, dynamic>? data;
  String err = '';
  // CHANGE THIS to your PC IP when testing on real phone, e.g. http://192.168.1.5:5000
  final base = 'http://10.0.2.2:5000';

  Future<void> load() async {
    try {
      final r = await http.get(Uri.parse('$base/api/home')).timeout(const Duration(seconds: 5));
      setState(() { data = jsonDecode(r.body); err = ''; });
    } catch (e) {
      setState(() { err = e.toString(); });
    }
  }

  @override
  void initState() { super.initState(); load(); }

  @override
  Widget build(BuildContext context) {
    final counts = (data?['counts'] as Map<String, dynamic>?) ?? {};
    final last = data?['last_seal'] as Map<String, dynamic>?;
    return Scaffold(
      appBar: AppBar(title: const Text('POND'), backgroundColor: Colors.black, actions: [IconButton(icon: const Icon(Icons.refresh), onPressed: load)]),
      body: data == null
        ? Center(child: err.isEmpty ? const CircularProgressIndicator() : Text('Error: $err\n\nCheck base URL: $base', textAlign: TextAlign.center))
        : ListView(padding: const EdgeInsets.all(16), children: [
            Container(padding: const EdgeInsets.all(20), decoration: BoxDecoration(color: const Color(0xFF141414), borderRadius: BorderRadius.circular(16), border: Border.all(color: Colors.white12)),
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                const Text('SEALS', style: TextStyle(color: Colors.grey, letterSpacing: 2)),
                Text('${data!['seals']}', style: const TextStyle(fontSize: 48, fontWeight: FontWeight.bold)),
                Text('HEAD ${data!['head']}', style: const TextStyle(fontFamily: 'monospace', color: Colors.greenAccent)),
                if (last != null) Padding(padding: const EdgeInsets.only(top: 8), child: Text('Last: ${last['ts']}  •  ${last['packet']}  •  ${last['note']}', style: const TextStyle(color: Colors.grey))),
              ])),
            const SizedBox(height: 16),
            const Text('DOMAINS', style: TextStyle(color: Colors.grey, letterSpacing: 2)),
            const SizedBox(height: 8),
            ...counts.entries.map((e) {
              final v = e.value as Map<String, dynamic>;
              return Card(color: const Color(0xFF141414), child: ListTile(
                title: Text(e.key.toUpperCase()),
                subtitle: Text('World ${v['world']}  •  Library ${v['library']}  •  Papers ${v['papers']}'),
                trailing: Text('${v['total']}', style: const TextStyle(fontSize: 20, fontWeight: FontWeight.bold)),
              ));
            }),
          ]),
    );
  }
}
