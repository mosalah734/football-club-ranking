from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

DATA_PATH = os.path.join(os.path.dirname(__file__), 'data', 'team_data.json')

def load_data():
    with open(DATA_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)

@app.route('/')
def index():
    data = load_data()
    leagues = data['leagues']
    teams = sorted(data['teams'], key=lambda x: x['power_rating'], reverse=True)[:20]
    return render_template('index.html', leagues=leagues, top_teams=teams)

@app.route('/rank')
def rank():
    data = load_data()
    leagues = data['leagues']
    
    league_filter = request.args.get('league', '')
    sort_by = request.args.get('sort', 'power_rating')
    
    teams = data['teams']
    
    if league_filter:
        teams = [t for t in teams if t['league'] == league_filter]
    
    if sort_by == 'honor_score':
        teams = sorted(teams, key=lambda x: x['honor_score'], reverse=True)
    else:
        teams = sorted(teams, key=lambda x: x['power_rating'], reverse=True)
    
    return render_template('rank.html', leagues=leagues, teams=teams, 
                           selected_league=league_filter, selected_sort=sort_by)

@app.route('/detail/<team_id>')
def detail(team_id):
    data = load_data()
    leagues = data['leagues']
    team = next((t for t in data['teams'] if t['id'] == team_id), None)
    
    if not team:
        return "球队不存在", 404
    
    league_name = next((l['name'] for l in leagues if l['id'] == team['league']), '')
    
    return render_template('detail.html', team=team, league_name=league_name, leagues=leagues)

@app.route('/search')
def search():
    query = request.args.get('q', '').lower()
    data = load_data()
    
    results = [t for t in data['teams'] 
               if query in t['name'].lower() or query in t['english_name'].lower()]
    
    return jsonify(results)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)