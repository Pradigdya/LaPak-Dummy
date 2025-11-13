from flask import Flask, render_template, request, redirect, url_for, jsonify
import os

app = Flask(__name__, static_folder='Static', static_url_path='/static')

warga_laporan1 = [
    {
        'id': 1,
        'namaPelapor': 'Ahmad Fauzi',
        'rtRw': 'RT 05/RW 03',
        'lokasiJalan': 'Jalan Merdeka No. 15',
        'tingkatKerusakan': 'Parah',
        'deskripsiKerusakan': 'Jalan mengalami kerusakan yang cukup parah dengan banyak lubang besar'
    },
    {
        'id': 2,
        'namaPelapor': 'Siti Nurhaliza',
        'rtRw': 'RT 08/RW 02',
        'lokasiJalan': 'Jalan Diponegoro',
        'tingkatKerusakan': 'Sedang',
        'deskripsiKerusakan': 'Retak besar di beberapa bagian jalan'
    },
    {
        'id': 3,
        'namaPelapor': 'Budi Santoso',
        'rtRw': 'RT 03/RW 01',
        'lokasiJalan': 'Jalan Gatot Subroto',
        'tingkatKerusakan': 'Ringan',
        'deskripsiKerusakan': 'Ada beberapa retak kecil di permukaan jalan'
    }
]

warga_laporan2 = [
    {
        'id': 1,
        'namaPelapor': 'Dewi Sartika',
        'alamatLengkap': 'Jl. Sudirman No. 25, RT 07/RW 04',
        'jenisMasalah': 'Sampah Menumpuk',
        'tanggalKejadian': '2024-11-12',
        'prioritas': 'Tinggi'
    },
    {
        'id': 2,
        'namaPelapor': 'Rizki Pratama',
        'alamatLengkap': 'Jl. Ahmad Yani No. 10, RT 02/RW 01',
        'jenisMasalah': 'Bau Tidak Sedap',
        'tanggalKejadian': '2024-11-10',
        'prioritas': 'Sedang'
    },
    {
        'id': 3,
        'namaPelapor': 'Indah Permata',
        'alamatLengkap': 'Jl. Pahlawan No. 5, RT 06/RW 03',
        'jenisMasalah': 'Tempat Sampah Penuh',
        'tanggalKejadian': '2024-11-08',
        'prioritas': 'Rendah'
    }
]

next_id_laporan1 = 4
next_id_laporan2 = 4

@app.route('/')
def home():
    return render_template('profile.html')

@app.route('/laporan')
def laporan():
    return render_template('laporan.html')

@app.route('/laporan/1')
def laporan1():
    return render_template('laporan1.html', warga=warga_laporan1)

@app.route('/laporan/2')
def laporan2():
    return render_template('laporan2.html', warga=warga_laporan2)

@app.route('/tentang')
def tentang():
    return render_template('tentang.html')

@app.route('/api/warga1', methods=['POST'])
def create_warga1():
    global next_id_laporan1
    namaPelapor = request.form.get('namaPelapor')
    rtRw = request.form.get('rtRw')
    lokasiJalan = request.form.get('lokasiJalan')
    tingkatKerusakan = request.form.get('tingkatKerusakan')
    deskripsiKerusakan = request.form.get('deskripsiKerusakan')
    new_warga = {
        'id': next_id_laporan1,
        'namaPelapor': namaPelapor,
        'rtRw': rtRw,
        'lokasiJalan': lokasiJalan,
        'tingkatKerusakan': tingkatKerusakan,
        'deskripsiKerusakan': deskripsiKerusakan
    }
    warga_laporan1.append(new_warga)
    next_id_laporan1 += 1
    return render_template('laporan1.html', warga=warga_laporan1)

@app.route('/api/warga1', methods=['GET'])
def get_all_warga1():
    return jsonify({'success': True, 'data': warga_laporan1})

@app.route('/api/warga1/<int:id>', methods=['PUT'])
def update_warga1(id):
    data = request.get_json()
    for w in warga_laporan1:
        if w['id'] == id:
            w['namaPelapor'] = data.get('namaPelapor', w['namaPelapor'])
            w['rtRw'] = data.get('rtRw', w['rtRw'])
            w['lokasiJalan'] = data.get('lokasiJalan', w['lokasiJalan'])
            w['tingkatKerusakan'] = data.get('tingkatKerusakan', w['tingkatKerusakan'])
            w['deskripsiKerusakan'] = data.get('deskripsiKerusakan', w['deskripsiKerusakan'])
            return jsonify(success=True)
    return jsonify(success=False)

@app.route('/api/warga1/<int:id>', methods=['DELETE'])
def delete_warga1(id):
    global warga_laporan1
    warga_laporan1 = [w for w in warga_laporan1 if w['id'] != id]
    return jsonify(success=True)

@app.route('/api/warga2', methods=['POST'])
def create_warga2():
    global next_id_laporan2
    namaPelapor = request.form.get('namaPelapor')
    alamatLengkap = request.form.get('alamatLengkap')
    jenisMasalah = request.form.get('jenisMasalah')
    tanggalKejadian = request.form.get('tanggalKejadian')
    prioritas = request.form.get('prioritas')
    new_warga = {
        'id': next_id_laporan2,
        'namaPelapor': namaPelapor,
        'alamatLengkap': alamatLengkap,
        'jenisMasalah': jenisMasalah,
        'tanggalKejadian': tanggalKejadian,
        'prioritas': prioritas
    }
    warga_laporan2.append(new_warga)
    next_id_laporan2 += 1
    return render_template('laporan2.html', warga=warga_laporan2)

@app.route('/api/warga2', methods=['GET'])
def get_all_warga2():
    return jsonify({'success': True, 'data': warga_laporan2})

@app.route('/api/warga2/<int:id>', methods=['PUT'])
def update_warga2(id):
    data = request.get_json()
    for w in warga_laporan2:
        if w['id'] == id:
            w['namaPelapor'] = data.get('namaPelapor', w['namaPelapor'])
            w['alamatLengkap'] = data.get('alamatLengkap', w['alamatLengkap'])
            w['jenisMasalah'] = data.get('jenisMasalah', w['jenisMasalah'])
            w['tanggalKejadian'] = data.get('tanggalKejadian', w['tanggalKejadian'])
            w['prioritas'] = data.get('prioritas', w['prioritas'])
            return jsonify(success=True)
    return jsonify(success=False)

@app.route('/api/warga2/<int:id>', methods=['DELETE'])
def delete_warga2(id):
    global warga_laporan2
    warga_laporan2 = [w for w in warga_laporan2 if w['id'] != id]
    return jsonify(success=True)

if __name__ == '__main__':
    app.run(debug=True)