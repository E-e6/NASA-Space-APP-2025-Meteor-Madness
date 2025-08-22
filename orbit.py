from skyfield.api import load

# Load planetary ephemeris (includes Earth)
ephemeris = load('de421.bsp')
earth = ephemeris['earth']

# Placeholder asteroid (Moon used as demo)
asteroid_name = 'Impactor-2025'
asteroid = ephemeris['moon']

ts = load.timescale()

def get_asteroid_position():
    """
    Returns current position of the asteroid relative to Earth in km.
    """
    t = ts.now()
    astrometric = earth.at(t).observe(asteroid)
    distance = astrometric.distance().km
    ra, dec, _ = astrometric.radec()

    return {
        'name': asteroid_name,
        'datetime_utc': t.utc_iso(),
        'ra_degrees': ra.degrees,
        'dec_degrees': dec.degrees,
        'distance_km': distance
    }

if __name__ == "__main__":
    pos = get_asteroid_position()
    print("Asteroid Position:", pos)