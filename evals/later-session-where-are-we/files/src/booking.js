const PLACES = 12;

function placesLeft(session) {
  return PLACES - session.bookings.length;
}

function book(session, name) {
  if (placesLeft(session) <= 0) throw new Error("full");
  session.bookings.push(name);
  return session;
}

module.exports = { PLACES, placesLeft, book };
