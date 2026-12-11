import pygame
import board
import colors
import move

class ChessBoard(board.Board):

    ASCII_FOR_LOWER_CASE_A = 97

    DARK_PLAYER = colors.BLACK_COLOR
    LIGHT_PLAYER = colors.WHITE_COLOR

    HIGHLIGHT_COLOR = colors.ORANGE_COLOR
    CHECK_COLOR = colors.YELLOW_COLOR
    CHECKMATE_COLOR = colors.RED_COLOR

    players = [LIGHT_PLAYER, DARK_PLAYER]
    player_colors = [DARK_PLAYER, LIGHT_PLAYER]
    DARK_SQUARE = False
    LIGHT_SQUARE = True

    KING = "K"
    QUEEN = "Q"
    ROOK = "R"
    BISHOP = "B"
    KNIGHT = "N"
    PAWN = "P"

    PIECES = [KING, QUEEN, ROOK, BISHOP, KNIGHT, PAWN]

    DARK_PIECES = {
        KING : "♚",
        QUEEN : "♛",
        ROOK : "♜",
        BISHOP : "♝",
        KNIGHT : "♞",
        PAWN : "♟"
    }
    LIGHT_PIECES = {
        KING : "♔",
        QUEEN : "♕",
        ROOK : "♖",
        BISHOP : "♗",
        KNIGHT : "♘",
        PAWN : "♙"
    }

    __DEFAULT_FEN_END = " w KQkq - 0 1"
    __STARTING_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR" + __DEFAULT_FEN_END

    def __init__(self, square_size, fen=None) -> None:
        board.Board.__init__(self, 8, 8, square_size)
        if not fen:
            fen = self.__STARTING_FEN
        self.configuration = self.from_fen(fen)
        self.current_player = self.LIGHT_PLAYER
        self.has_white_king_moved = False
        self.has_black_king_moved = False
        self.has_white_short_castle_rook_moved = False
        self.has_white_long_castle_rook_moved = False
        self.has_black_short_castle_rook_moved = False
        self.has_black_long_castle_rook_moved = False

        self.white_en_passant_target_file = None
        self.black_en_passant_target_file = None
        self.white_en_passant_pawn = None
        self.black_en_passant_pawn = None

        self.moves = []
        self.position_history = []  # list of position keys to detect draws
        self._record_position()  # record initial position

        self.fifty_move_counter = 0  # half-move counter for fifty-move rule

    def _get_position_key(self):
        """Generate a unique key for the current board position (for repetition detection)."""
        fen = self.to_fen()
        return fen

    def _record_position(self):
        """Record the current board position in the history."""
        self.position_history.append(self._get_position_key())

    def get_default_fen_end(self):
        return self.__DEFAULT_FEN_END
    
    def next_square(self, file, row):
        file += 1
        if file == 8:
            file = 0
            row += 1
        return file, row
    
    def from_fen(self, fen : str):
        fen_configuration = {}
        fens = fen.split(" ")
        position = fens[0]
        lines = position.split("/")
        current_row = 0
        current_file = 0
        for i, line in enumerate(lines):
            contents = [character for character in line]
            for piece in contents:
                if piece.isalnum():
                    if piece.isalpha():
                        square = self.get_file(current_file) + self.get_row(current_row)
                        fen_configuration[square] = piece
                        current_file, current_row = self.next_square(current_file, current_row)
                    else:
                        number_of_empty_squares = int(piece)
                        for _ in range(number_of_empty_squares):
                            current_file, current_row = self.next_square(current_file, current_row)
                else:
                    raise Exception(f"Unexpected fen content: {piece} in {contents}")
        return fen_configuration

    def get_fen_row(self, row):
        fen_row = ""
        empty_squares = 0
        for file in range(8):
            piece = self.get_piece(self.get_file(file)+str(8-row+1))
            if piece == None:
                empty_squares += 1
            else:
                if empty_squares > 0:
                    fen_row += str(empty_squares)
                    empty_squares = 0
                fen_row += piece
            # Handle line without a piece
            if file == 7 and empty_squares > 0:
                fen_row += str(empty_squares)
        return fen_row

    def to_fen(self) -> str:
        fen = ""
        for i in range(8):
            row = self.get_fen_row(i+1)
            fen += row
            if i < self.columns - 1:
                fen += "/"
        return fen + self.get_default_fen_end()
    
    def get_row(self, row):
        return str(8 - row)

    def get_file(self, column):
        return chr(column + ChessBoard.ASCII_FOR_LOWER_CASE_A)

    def get_area(self, row, column):
        return (row * self.square_size, column * self.square_size, self.square_size, self.square_size)

    def get_color(self, square):
        if square == ChessBoard.DARK_SQUARE:
            return colors.GREY_COLOR
        return colors.WHITE_COLOR
    
    def draw_square(self, window, row, column, square):
        pygame.draw.rect(window, self.get_color(square), self.get_area(row, column))

    def highlight_square(self, window, row, column, color=HIGHLIGHT_COLOR):
        pygame.draw.rect(window, color, self.get_area(row, column), 3)

    def switch_color(self, square):
        if square == ChessBoard.LIGHT_SQUARE:
            return ChessBoard.DARK_SQUARE
        return ChessBoard.LIGHT_SQUARE
    
    def draw(self, window, legal_moves=[]):
        square = ChessBoard.LIGHT_SQUARE
        for row in range(self.rows):
            for column in range(self.columns):
                self.draw_square(window, row, column, square)
                square = self.switch_color(square)
            square = self.switch_color(square)
    
    def get_position_player(self, piece : str):
        if piece.islower():
            return self.DARK_PLAYER
        return self.LIGHT_PLAYER

    def get_positions(self, player_color):
        positions = []
        for position in self.configuration.items():
            piece = position[1]
            if piece is not None and self.get_position_player(piece) == player_color:
                positions.append(position)
        return positions

    def get_piece_color(self, piece:str, player):
        pieces = self.DARK_PIECES
        if player == self.players[0]:
            pieces = self.LIGHT_PIECES
        return pieces[piece.upper()]
    
    def place_pieces(self, window):
        for player in self.players:
            for square, piece in self.get_positions(player):
                piece_sprite = self.get_piece_color(piece, player)
                coordinates = self.get_square_coordinates(square)
                
                self.draw_piece(window, piece_sprite, coordinates)
    
    def convert(self, file : str) -> int:
        return ord(file) - ChessBoard.ASCII_FOR_LOWER_CASE_A
    
    def get_highlight_square_coordinates(self, square):
        file, row = self.from_square(square)
        coordinates = file * self.square_size, self.square_size * row
        return coordinates
    
    def get_square_coordinates(self, square):
        file, row = self.from_square(square)
        coordinates = file * self.square_size, self.square_size * row - 20
        return coordinates

    def draw_piece(self, window, piece, coordinates):
        font = pygame.font.SysFont("segoeuisymbol", int(self.square_size))
        label = font.render(piece, 1, colors.BLACK_COLOR)
        window.blit(label, coordinates)

    def get_clicked_square(self, position):
        file, row = position
        f = self.get_file(int(file/self.square_size))
        r = self.get_row(int(row/self.square_size))
        clicked_square = f"{f}{r}"
        return clicked_square
    
    def did_click_on_player_piece(self, square) -> bool:
        piece = self.configuration.get(square)
        return piece is not None and self.current_player == self.get_position_player(piece)

    def get_piece(self, square):
        return self.configuration.get(square)

    def get_other_player(self, player):
        if player == self.players[0]:
            return self.players[1]
        return self.players[0]
    
    def is_pawn_stuck(self, square:str) -> bool:
        next_row = int(square[1]) + self.get_direction(square)
        forward_square = square[0] + str(next_row)
        if self.configuration.get(forward_square) is None:
            return False
        return self.get_player_from_square(forward_square) == self.get_other_player(self.current_player)

    def is_white_player(self, square):
        return self.get_player_from_square(square) == self.LIGHT_PLAYER

    def get_direction(self, square):
        return 1 if self.is_white_player(square) else -1

    def get_pawn_legal_moves(self, square:str):
        legal_moves = []
        file = square[0]
        row = int(square[1])
        is_white_player = self.is_white_player(square)
        is_white_starting_position = row == 2 and is_white_player
        is_black_starting_position = row == 7 and not is_white_player
        direction = self.get_direction(square)
        if not self.is_pawn_stuck(square):
            if is_white_starting_position or is_black_starting_position:
                legal_moves.append(f"{file}{row+2*direction}")
            if 0 < row+1*direction <= 8:
                legal_moves.append(f"{file}{row+1*direction}")
        illegal_moves = []
        for move in legal_moves:
            if self.configuration.get(move) is not None:
                illegal_moves.append(move)
        for move in illegal_moves:
            legal_moves.remove(move)
        legal_moves.extend(self.get_pieces_attacked_by(square))
        return legal_moves

    def get_moves(self, square, direction_x, direction_y):
        legal_moves = []
        for _ in range(2):
            direction_x *= -1
            for _ in range(2):
                direction_y *= -1
                squares_ahead = self.get_squares_ahead(square, direction_x, direction_y)
                for square_ahead in squares_ahead:
                    if square_ahead not in legal_moves:
                        legal_moves.append(square_ahead)
        return legal_moves

    def get_bishop_legal_moves(self, square:str):
        return self.get_moves(square, -1, 1)

    def get_knight_moves(self, square, file_move, row_move):
        legal_moves = []
        for _ in range(2):
            for _ in range(2):
                column, line = self.from_square(square)
                if 0 <= line + row_move < 8:
                    target_square = self.to_square(column + file_move, line + row_move)
                    if self.is_on_board(target_square):
                        legal_moves.append(target_square)
                row_move *= -1
                if row_move > 0:
                    file_move *= -1
        return legal_moves
    
    def get_knight_legal_moves(self, square:str):
        moves = []
        moves.extend(self.get_knight_moves(square, 2, 1))
        moves.extend(self.get_knight_moves(square, 1, 2))
        legal_moves = []
        for move in moves:
            if self.configuration.get(move) is None or self.get_player_from_square(move) != self.current_player:
                legal_moves.append(move)
        return legal_moves

    def get_rook_legal_moves(self, square:str):
        legal_moves = self.get_moves(square, 0, 1)
        legal_moves.extend(self.get_moves(square, 1, 0))
        return legal_moves

    def get_queen_legal_moves(self, square:str):
        legal_moves = self.get_bishop_legal_moves(square)
        legal_moves.extend(self.get_rook_legal_moves(square))
        return legal_moves

    def get_attackers(self, square:str):
        possible_attackers = []
        possible_attackers.extend(self.get_squares_ahead(square, -1, -1))
        possible_attackers.extend(self.get_squares_ahead(square, -1, 0))
        possible_attackers.extend(self.get_squares_ahead(square, -1, 1))
        possible_attackers.extend(self.get_squares_ahead(square, 0, -1))
        possible_attackers.extend(self.get_squares_ahead(square, 0, 1))
        possible_attackers.extend(self.get_squares_ahead(square, 1, -1))
        possible_attackers.extend(self.get_squares_ahead(square, 1, 0))
        possible_attackers.extend(self.get_squares_ahead(square, 1, 1))
        attackers = []
        for possible_attacker in possible_attackers:
            if self.get_piece(possible_attacker) is not None and self.get_player_from_square(possible_attacker) != self.current_player:
                legal_moves = self.get_legal_moves(self.get_piece(possible_attacker), possible_attacker)
                if square in legal_moves:
                    attackers.append(possible_attacker)
        return attackers
    
    def is_attacked(self, square:str) -> bool:
        return len(self.get_attackers(square)) > 0

    def is_square_attacked_by_player(self, square: str, attacking_player) -> bool:
        """
        Check if `square` is attacked by any piece of `attacking_player` without using
        get_legal_moves (to avoid recursion). Uses raw piece movement rules.
        """
        col, line = self.from_square(square)
        # Knight attacks
        knight_offsets = [(2,1),(1,2),(-1,2),(-2,1),(-2,-1),(-1,-2),(1,-2),(2,-1)]
        for dx, dy in knight_offsets:
            c = col + dx
            r = line + dy
            if 0 <= c < 8 and 0 <= r < 8:
                sq = self.get_file(c) + self.get_row(r)
                p = self.configuration.get(sq)
                if p is not None and self.get_player_from_square(sq) == attacking_player and p.lower() == 'n':
                    return True

        # Pawn attacks
        # From the target square, look backward against the attacker's pawn direction.
        pawn_dy = 1 if attacking_player == self.LIGHT_PLAYER else -1
        for dx in (-1, 1):
            c = col + dx
            r = line + pawn_dy
            if 0 <= c < 8 and 0 <= r < 8:
                sq = self.get_file(c) + self.get_row(r)
                p = self.configuration.get(sq)
                if p is not None and self.get_player_from_square(sq) == attacking_player and p.lower() == 'p':
                    return True

        # King adjacency
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                c = col + dx
                r = line + dy
                if 0 <= c < 8 and 0 <= r < 8:
                    sq = self.get_file(c) + self.get_row(r)
                    p = self.configuration.get(sq)
                    if p is not None and self.get_player_from_square(sq) == attacking_player and p.lower() == 'k':
                        return True

        # Sliding pieces: rook, bishop, queen
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        for dx, dy in directions:
            c = col + dx
            r = line + dy
            while 0 <= c < 8 and 0 <= r < 8:
                sq = self.get_file(c) + self.get_row(r)
                p = self.configuration.get(sq)
                if p is not None:
                    if self.get_player_from_square(sq) == attacking_player:
                        pt = p.lower()
                        if dx == 0 or dy == 0:
                            # orthogonal direction -> rook or queen
                            if pt == 'r' or pt == 'q':
                                return True
                        if abs(dx) == abs(dy):
                            # diagonal direction -> bishop or queen
                            if pt == 'b' or pt == 'q':
                                return True
                    break
                c += dx
                r += dy

        return False

    def get_king_legal_moves(self, king_square:str):
        moves = []
        moves.extend(self.get_squares_ahead(king_square, -1, 1, limit=1))
        moves.extend(self.get_squares_ahead(king_square, -1, 0, limit=1))
        moves.extend(self.get_squares_ahead(king_square, -1, -1, limit=1))
        moves.extend(self.get_squares_ahead(king_square, 0, -1, limit=1))
        moves.extend(self.get_squares_ahead(king_square, 0, 1, limit=1))
        moves.extend(self.get_squares_ahead(king_square, 1, -1, limit=1))
        moves.extend(self.get_squares_ahead(king_square, 1, 0, limit=1))
        moves.extend(self.get_squares_ahead(king_square, 1, 1, limit=1))
        possible_moves = []
        for move in moves:
            if self.configuration.get(move) is None or self.get_player_from_square(move) != self.current_player:
                possible_moves.append(move)
        legal_moves = []
        king = self.get_piece(king_square)
        if len(possible_moves) > 0:
            for possible_move in possible_moves:
                saved_configuration = self.configuration.copy()
                self.configuration[possible_move] = king
                self.configuration[king_square] = None
                if not self.is_square_attacked_by_player(
                    possible_move, self.get_other_player(self.current_player)
                ):
                    legal_moves.append(possible_move)
                self.configuration = saved_configuration
        return legal_moves

    def get_short_castle_move(self, square):
        is_white = self.current_player == self.LIGHT_PLAYER
        king_moved = self.has_white_king_moved if is_white else self.has_black_king_moved
        rook_moved = self.has_white_short_castle_rook_moved if is_white else self.has_black_short_castle_rook_moved
        king_square, rook_square, transit_squares, destination = (
            ("e1", "h1", ("f1", "g1"), "g1") if is_white
            else ("e8", "h8", ("f8", "g8"), "g8")
        )
        expected_king = "K" if is_white else "k"
        expected_rook = "R" if is_white else "r"
        if (
            king_moved
            or rook_moved
            or square != king_square
            or self.configuration.get(king_square) != expected_king
            or self.configuration.get(rook_square) != expected_rook
        ):
            return []
        enemy = self.get_other_player(self.current_player)
        saved_king = self.configuration[king_square]
        self.configuration[king_square] = None
        for square_to_check in transit_squares:
            if self.configuration.get(square_to_check) is not None:
                self.configuration[king_square] = saved_king
                return []
            if self.is_square_attacked_by_player(square_to_check, enemy):
                self.configuration[king_square] = saved_king
                return []
        saved_destination = self.configuration.get(destination)
        self.configuration[destination] = saved_king
        destination_attacked = self.is_square_attacked_by_player(destination, enemy)
        self.configuration[king_square] = saved_king
        self.configuration[destination] = saved_destination
        if destination_attacked:
            return []
        return [destination]
    
    def get_long_castle_move(self, square):
        is_white = self.current_player == self.LIGHT_PLAYER
        king_moved = self.has_white_king_moved if is_white else self.has_black_king_moved
        rook_moved = self.has_white_long_castle_rook_moved if is_white else self.has_black_long_castle_rook_moved
        king_square, rook_square, empty_squares, transit_squares, destination = (
            ("e1", "a1", ("b1", "c1", "d1"), ("d1", "c1"), "c1") if is_white
            else ("e8", "a8", ("b8", "c8", "d8"), ("d8", "c8"), "c8")
        )
        expected_king = "K" if is_white else "k"
        expected_rook = "R" if is_white else "r"
        if (
            king_moved
            or rook_moved
            or square != king_square
            or self.configuration.get(king_square) != expected_king
            or self.configuration.get(rook_square) != expected_rook
        ):
            return []
        for square_to_check in empty_squares:
            if self.configuration.get(square_to_check) is not None:
                return []
        for square_to_check in transit_squares:
            if self.is_square_attacked_by_player(square_to_check, self.get_other_player(self.current_player)):
                return []
        return [destination]
    
    def from_square(self, square:str):
        column = self.convert(square[0])
        line = 8 - int(square[1])
        return column, line

    def to_square(self, column, line):
        file = self.get_file(column)
        row = self.get_row(line)
        square = f"{file}{row}"
        return square

    def is_on_board(self, square):
        column, line = self.from_square(square)
        return 0 <= column < 8 and 0 <= line < 8

    def get_squares_ahead(self, square, direction_x, direction_y, limit = None):
        squares_ahead = []
        column, line = self.from_square(square)
        while True:
            column += direction_x
            line -= direction_y
            square_ahead = self.to_square(column, line)
            if not self.is_on_board(square_ahead):
                break
            if self.configuration.get(square_ahead) is None:
                squares_ahead.append(square_ahead)
            else:
                squares_ahead_player = self.get_player_from_square(square_ahead)
                piece = self.get_piece(square)
                piece_ahead = self.get_piece(square_ahead)
                if piece_ahead is None:
                    squares_ahead.append(square_ahead)
                if squares_ahead_player is not None and (piece is None or squares_ahead_player != self.get_player_from_square(square)):
                    squares_ahead.append(square_ahead)
                break
            if limit is not None:
                break
        return squares_ahead

    def get_board_coordinates(self, square):
        column, row = square[:]
        row = 8 - int(row)
        column = self.convert(column)
        return column, row

    def get_pieces_attacked_by(self, square:str) -> [str]:
        attacked_pieces = []
        piece = self.get_piece(square)
        column, row = self.get_board_coordinates(square)
        attackable_squares = []
        direction = -1 if piece.isupper() else 1
        attacking_player = self.get_player_from_square(square)
        if piece.lower() == "p":
            attack_directions = [(-1, direction), (1, direction)]
            attack_range = 1
        if piece.lower() == "k":
            attack_directions = [
                (1,  -1), (1,  0), (1,  1),
                (0,  -1),          (0,  1), 
                (-1, -1), (-1, 0), (-1, 1)
            ]
            attack_range = 1

        for i in range(attack_range):
            for attack_direction in attack_directions:
                attackable_square = (column + attack_direction[0] * (i + 1), row + attack_direction[1] * (i + 1))
                attackable_squares.append(attackable_square)
        for attackable_square in attackable_squares:
            target_square = self.get_file(attackable_square[0]) + self.get_row(attackable_square[1])
            piece = self.get_piece(target_square)
            if piece is not None:
                piece_player = self.get_player_from_square(target_square)
                other_player = self.get_other_player(attacking_player)
                if piece_player == other_player:
                    attacked_pieces.append(target_square)
        return attacked_pieces

    def get_player_from_square(self, square):
        piece = self.get_piece(square)
        if piece == None:
            raise Exception(f"square {square} is empty")
        return self.LIGHT_PLAYER if piece.isupper() else self.DARK_PLAYER
    
    def get_legal_moves(self, piece:str, square):
        legal_moves = []
        piece_upper = piece.upper()
        if piece_upper == self.PAWN:
            legal_moves.extend(self.get_pawn_legal_moves(square))
            legal_moves.extend(self.get_en_passant_move(square))
        if piece_upper == self.BISHOP:
            legal_moves.extend(self.get_bishop_legal_moves(square))
        if piece_upper == self.KNIGHT:
            legal_moves.extend(self.get_knight_legal_moves(square))
        if piece_upper == self.ROOK:
            legal_moves.extend(self.get_rook_legal_moves(square))
        if piece_upper == self.QUEEN:
            legal_moves.extend(self.get_queen_legal_moves(square))
        if piece_upper == self.KING:
            legal_moves.extend(self.get_king_legal_moves(square))
            legal_moves.extend(self.get_short_castle_move(square))
            legal_moves.extend(self.get_long_castle_move(square))

        # Filter out moves that would leave the moving piece's own king in check (handle pins)
        if piece_upper != self.KING and len(legal_moves) > 0:
            filtered = []
            # determine the owner of the piece on `square` (could be different from current_player when
            # get_legal_moves is called from routines inspecting opponent moves)
            try:
                piece_owner = self.get_player_from_square(square)
            except Exception:
                piece_owner = self.current_player
            other_player = self.get_other_player(piece_owner)
            for mv in legal_moves:
                # save state
                saved_configuration = self.configuration.copy()
                saved_white_ept = self.white_en_passant_target_file
                saved_black_ept = self.black_en_passant_target_file
                saved_white_ep_pawn = self.white_en_passant_pawn
                saved_black_ep_pawn = self.black_en_passant_pawn
                # simulate the move
                if piece_upper == self.PAWN:
                    # handle en passant capture in simulation
                    self.handle_pawn_move_logic(square, mv)
                self.configuration[mv] = self.configuration.get(square)
                self.configuration[square] = None
                # find the king square belonging to the moving piece's owner
                king_square = None
                for sq, pc in self.configuration.items():
                    if pc is not None and pc.lower() == 'k' and self.get_player_from_square(sq) == piece_owner:
                        king_square = sq
                        break
                attacked = False
                if king_square is not None:
                    attacked = self.is_square_attacked_by_player(king_square, other_player)
                # revert state
                self.configuration = saved_configuration
                self.white_en_passant_target_file = saved_white_ept
                self.black_en_passant_target_file = saved_black_ept
                self.white_en_passant_pawn = saved_white_ep_pawn
                self.black_en_passant_pawn = saved_black_ep_pawn
                if not attacked:
                    filtered.append(mv)
            legal_moves = filtered
        return legal_moves

    def move(self, from_square, to_square):
        # Track capture and pawn move for fifty-move rule
        captured_piece = self.get_piece(to_square)
        is_capture = captured_piece is not None
        # ...existing code...
        piece_on_from_square = self.get_piece(from_square)
        piece = piece_on_from_square.upper()
        color = self.get_player_from_square(from_square)
        # ...existing code for move recording...
        self.moves.extend([move.Move(color, piece, from_square, to_square)])
        if piece == self.KING:
            if self.get_player_from_square(from_square) == self.LIGHT_PLAYER:
                self.has_white_king_moved = True
            else:
                self.has_black_king_moved = True
        if piece == self.ROOK:
            if self.get_player_from_square(from_square) == self.LIGHT_PLAYER:
                if from_square == "h1":
                    self.has_white_short_castle_rook_moved = True
                if from_square == "a1":
                    self.has_white_long_castle_rook_moved = True
            else:
                if from_square == "h8":
                    self.has_black_short_castle_rook_moved = True
                if from_square == "a8":
                    self.has_black_long_castle_rook_moved = True
        if piece == self.PAWN:
            self.handle_pawn_move_logic(from_square, to_square)
        is_castling = piece == self.KING and abs(
            self.from_square(to_square)[0] - self.from_square(from_square)[0]
        ) == 2
        if is_castling:
            if to_square[0] == "g":
                rook_from, rook_to = ("h1", "f1") if piece_on_from_square.isupper() else ("h8", "f8")
            else:
                rook_from, rook_to = ("a1", "d1") if piece_on_from_square.isupper() else ("a8", "d8")
            self.configuration[rook_to] = self.configuration.get(rook_from)
            self.configuration[rook_from] = None
        self.configuration[to_square] = self.configuration.get(from_square)
        self.configuration[from_square] = None
        # Update fifty-move counter: reset if pawn moved or piece captured, else increment
        if piece == self.PAWN or is_capture:
            self.fifty_move_counter = 0
        else:
            self.fifty_move_counter += 1

        # Pawn promotion: if a pawn reaches the far rank, promote to a Queen by default
        # ...existing code for promotion...
        if piece == self.PAWN:
            try:
                col, line = self.from_square(to_square)
            except Exception:
                col = None
                line = None
            # ...existing code...
            if line is not None and self.configuration.get(to_square) is not None:
                if self.is_white_player(to_square) and line == 0:
                    self.configuration[to_square] = self.QUEEN
                if not self.is_white_player(to_square) and line == 7:
                    self.configuration[to_square] = self.QUEEN.lower()
        # Record the position after move for repetition/draw detection
        self._record_position()
        # self.draw_simple()
    
    def handle_pawn_move_logic(self, from_square, to_square):
        file, row = self.from_square(to_square)
        # flag for letting the other player use en passant
        is_white_player = self.is_white_player(from_square)
        if is_white_player and row == 4: # row is indexed from 0, row 3 means 8-3-1 = 4th row (A4-H4)
            self.black_en_passant_target_file = file
        if not is_white_player and row == 3: # row is indexed from 0, row 4 means 8-4-1 = 3rd row (A3-H3)
            self.white_en_passant_target_file = file
        
        # print(f"white_en_passant_target_file is {self.white_en_passant_target_file}")
        # print(f"black_en_passant_target_file is {self.black_en_passant_target_file}")
        
        # check if taking en passant
        if is_white_player:
            # print(f"white going from {from_square} to {to_square} - row is {row} and file is {file}")
            if row == 2: # row is indexed from 0, row 2 means 8-2-1 = 5th row (A5-H5)
                if self.white_en_passant_target_file is not None:
                    distance = self.white_en_passant_target_file - file
                    if distance == 0:
                        # take en passant
                        en_passant_square = self.get_file(self.white_en_passant_target_file) + str(5)
                        self.configuration[en_passant_square] = None
        else:
            # print(f"black going from {from_square} to {to_square} - row is {row} and file is {file}")
            if row == 5: # row is indexed from 0, row 5 means 8-5-1 = 2nd row (A2-H3)
                if self.black_en_passant_target_file is not None:
                    distance = self.black_en_passant_target_file - file
                    if distance == 0:
                        # take en passant
                        en_passant_square = self.get_file(self.black_en_passant_target_file) + str(4)
                        self.configuration[en_passant_square] = None
                        
    def _is_attacking_piece(self, attacking_player, attacked_square):
        return attacking_player != self.get_player_from_square(attacked_square)

    def _get_attacking_player(self, king_square):
        return self.DARK_PLAYER if self.get_position_player(king_square) == self.LIGHT_PLAYER else self.LIGHT_PLAYER

    def is_in_check(self, king_square:str):
        king = self.get_piece(king_square)
        if king is None or king.lower() != self.KING.lower():
            return False
        attacking_player = self.get_other_player(self.get_position_player(king))
        return self.is_square_attacked_by_player(king_square, attacking_player)
    
    def is_checkmate(self, king_square:str):
        king = self.get_piece(king_square)
        return self.is_in_check(king_square) and len(self.get_legal_moves(king, king_square)) == 0
    
    def switch_player(self):
        self.current_player = self.LIGHT_PLAYER if self.current_player == self.DARK_PLAYER else self.DARK_PLAYER
    
    def is_stalemated(self, player):
        # ...existing code...
        for square in self.configuration.keys():
            piece = self.configuration.get(square)
            if piece is not None and piece.lower() == "k":
                if player == self.LIGHT_PLAYER and piece.isupper():
                    king_square = square
                if player == self.DARK_PLAYER and piece.islower():
                    king_square = square
        king = self.get_piece(king_square)
        return not self.can_player_move_any_piece_except_king(player) and not self.is_in_check(king_square) and len(self.get_legal_moves(king, king_square)) == 0

    def is_threefold_repetition(self):
        """Check if the current position has occurred 3 or more times in game history."""
        current_key = self._get_position_key()
        count = self.position_history.count(current_key)
        return count >= 3

    def is_fifty_move_draw(self):
        """Check if 50 complete moves (100 half-moves) have passed without pawn move or capture."""
        return self.fifty_move_counter >= 100

    def is_insufficient_material(self):
        """Check if there is insufficient material for checkmate."""
        # Count material for each side (excluding kings)
        white_pieces = []
        black_pieces = []
        for square, piece in self.configuration.items():
            if piece is not None and piece.lower() != 'k':
                if piece.isupper():
                    white_pieces.append(piece.lower())
                else:
                    black_pieces.append(piece.lower())

        # If either side has pawns, rooks, or queens, there is sufficient material
        for piece_list in [white_pieces, black_pieces]:
            if 'p' in piece_list or 'r' in piece_list or 'q' in piece_list:
                return False

        # At this point, only knights and bishops remain (if any)
        # King vs King is insufficient
        if not white_pieces and not black_pieces:
            return True

        # King and one knight or one bishop vs King is insufficient
        if (len(white_pieces) <= 1 and len(black_pieces) == 0) or \
           (len(white_pieces) == 0 and len(black_pieces) <= 1):
            return True

        # King and one or more knights/bishops vs King and one or more knights/bishops
        # simplified: if total material is only knights and bishops, insufficient
        total_knights = white_pieces.count('n') + black_pieces.count('n')
        total_bishops = white_pieces.count('b') + black_pieces.count('b')
        total_pieces = len(white_pieces) + len(black_pieces)
        if total_pieces > 0 and total_knights + total_bishops == total_pieces:
            # Only knights and bishops remain; simplified check
            # King + Knight(s)/Bishop(s) vs King is insufficient
            if len(white_pieces) <= 1 or len(black_pieces) <= 1:
                return True

        return False

    def get_player_pieces(self, player) -> dict:
        player_pieces = {}
        for square, piece in self.configuration.items():
            if piece is not None:
                if player == self.LIGHT_PLAYER and piece.isupper():
                    player_pieces[square] = piece
                if player == self.DARK_PLAYER and piece.islower():
                    player_pieces[square] = piece
        return player_pieces
    
    def can_player_move_any_piece_except_king(self, player):
        pieces = self.get_player_pieces(player)
        for square, piece in pieces.items():
            if piece.lower() != "k" and len(self.get_legal_moves(piece, square)) > 0:
                return True
        return False
    
    def is_next_file(self, file, target_file):
        if target_file is None:
            return False
        diff1 = file - target_file
        diff2 = target_file - file
        is_next_file = (diff1 == 1) or (diff2 == 1)
        return is_next_file

    def get_en_passant_move(self, square):
        en_passant_move = []
        file, row = self.from_square(square)
        if self.is_white_player(square):
            if row == 3 and self.is_next_file(file, self.white_en_passant_target_file):
                en_passant_move.append(self.get_file(self.white_en_passant_target_file) + str(8 - row + 1))
        else:
            if row == 4 and self.is_next_file(file, self.black_en_passant_target_file):
                en_passant_move.append(self.get_file(self.black_en_passant_target_file) + str(8 - row - 1))
        return en_passant_move

    def __str__(self) -> str:
        return self.configuration
    
    def draw_simple(self):
        for line in range(self.rows):
            if line == 0:
                self.draw_top_border()
            self.draw_pieces(line)
            self.draw_square_coordinates(line)
            self.draw_bottom_border()
    
    def draw_top_border(self):
        self.new_line()
        for column in range(self.columns):
            print(" __", end="")
        self.new_line()
    
    def draw_pieces(self, line):
        self.draw_cell(line, "pieces")
    
    def draw_square_coordinates(self, line):
        self.draw_cell(line, "coordinates")
    
    def draw_cell(self, line, type):
        for column in range(self.columns):
            row = self.get_row(line)
            file = self.get_file(column)
            square = file + row
            if type == "pieces":
                if self.configuration.get(square) == None:
                    square_content = "  "
                else:
                    square_content = " " + self.configuration.get(square)
            elif type == "coordinates":
                square_content = square
            else:
                square_content = "  "
            print(f"|{square_content}", end="")
        print("|")

    def draw_bottom_border(self):
        for column in range(self.columns):
            print("|__", end="")
        print("|")
    
    def new_line(self):
        print()
